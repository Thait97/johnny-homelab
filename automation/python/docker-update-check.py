import json
import hashlib
import urllib.parse
import re
import subprocess
import urllib.request
from concurrent.futures import ThreadPoolExecutor

def docker(*args):
    return subprocess.check_output(
        ["docker", *args],
        text=True, timeout=20,
        stderr=subprocess.DEVNULL
    )

def remote_id(ref, image):
    raw = subprocess.check_output(
        ["docker", "buildx", "imagetools",
         "inspect", "--raw", ref],
        timeout=20,
        stderr=subprocess.DEVNULL
    )

    digest = "sha256:" + hashlib.sha256(raw).hexdigest()
    digests = {digest}
    manifest = json.loads(raw)

    if "@" in ref:
        repo, expected = ref.rsplit("@", 1)
        if digest != expected:
            raise ValueError("Manifest digest mismatch")
    else:
        repo = ref
        if ":" in repo.rsplit("/", 1)[-1]:
            repo = repo.rsplit(":", 1)[0]

    if "manifests" in manifest:
        matches = [
            m for m in manifest["manifests"]
            if m.get("platform", {}).get("architecture")
            == image["Architecture"]
            and m.get("platform", {}).get("os")
            == image["Os"]
        ]

        if len(matches) != 1:
            raise ValueError("Ambiguous platform")

        selected = matches[0]["digest"]

        raw = subprocess.check_output(
            ["docker", "buildx", "imagetools",
             "inspect", "--raw", repo + "@" + selected],
            timeout=20,
            stderr=subprocess.DEVNULL
        )

        if "sha256:" + hashlib.sha256(raw).hexdigest() != selected:
            raise ValueError("Platform manifest digest mismatch")

        digests.add(selected)
        manifest = json.loads(raw)

    config_digest = manifest["config"]["digest"]
    digests.add(config_digest)

    return digests, config_digest

def inspect_image(ref):
    return json.loads(docker("image", "inspect", ref))[0]

def ghcr_fetch(url, headers=None):
    import time

    for attempt in range(2):
        try:
            return subprocess.check_output(
                [
                    "curl", "-q", "-4", "--fail",
                    "--silent", "--location",
                    "--proto", "=https",
                    "--proto-redir", "=https",
                    "--connect-timeout", "5",
                    "--max-time", "10",
                    "--header", "@-", url
                ],
                input="".join(
                    f"{k}: {v}\\n".replace("\\n", "\n")
                    for k, v in (headers or {}).items()
                ).encode(),
                stderr=subprocess.DEVNULL,
                timeout=12
            )
        except (subprocess.CalledProcessError,
                subprocess.TimeoutExpired):
            if attempt == 1:
                raise
            time.sleep(2)

def registry_config(ref, digest):
    repo = ref.rsplit(":", 1)[0]

    if repo.startswith("ghcr.io/"):
        repo = repo[len("ghcr.io/"):]
        host = "ghcr.io"
        auth = "https://ghcr.io/token"
        service = "ghcr.io"
    elif "/" in repo and "." not in repo.split("/")[0]:
        host = "registry-1.docker.io"
        auth = "https://auth.docker.io/token"
        service = "registry.docker.io"
    else:
        raise ValueError("Unsupported registry")

    params = urllib.parse.urlencode({
        "scope": "repository:" + repo + ":pull",
        "service": service
    })

    if host == "ghcr.io":
        token = json.loads(
            ghcr_fetch(auth + "?" + params)
        )["token"]
    else:
        with urllib.request.urlopen(
            auth + "?" + params, timeout=15
        ) as response:
            token = json.load(response)["token"]

    request = urllib.request.Request(
        "https://" + host + "/v2/" + repo + "/blobs/" + digest,
        headers={"Authorization": "Bearer " + token}
    )

    if host == "ghcr.io":
        raw = ghcr_fetch(
            request.full_url,
            {"Authorization": "Bearer " + token}
        )
    else:
        with urllib.request.urlopen(request, timeout=15) as response:
            raw = response.read()

    if "sha256:" + hashlib.sha256(raw).hexdigest() != digest:
        raise ValueError("Config integrity mismatch")

    return json.loads(raw)

def content_matches(local, remote):
    return (
        local["RootFS"]["Layers"] == remote["rootfs"]["diff_ids"]
        and local["Config"] == remote["config"]
    )

def check_container(name, target=None):
    try:
        c = json.loads(docker("container", "inspect", name))[0]

        if not c["State"]["Running"]:
            return "UNKNOWN"

        ref = target or c["Config"]["Image"]
        image = inspect_image(c["Image"])
        digests, config_digest = remote_id(ref, image)

        if c["Image"] in digests:
            return "OK"

        remote = registry_config(ref, config_digest)

        if content_matches(image, remote):
            return "OK"

        try:
            staged = inspect_image(ref)
        except subprocess.CalledProcessError:
            staged = None

        if staged is not None:
            if (
                staged["Id"] in digests
                or content_matches(staged, remote)
            ):
                return "STAGED"

        return "AVAILABLE"

    except Exception:
        return "UNKNOWN"

def group(states):
    if "AVAILABLE" in states:
        return "AVAILABLE"
    if "UNKNOWN" in states:
        return "UNKNOWN"
    if "STAGED" in states:
        return "STAGED"
    return "OK"

def immich():
    try:
        names = ["immich_server", "immich_machine_learning"]
        refs = [
            json.loads(docker("container", "inspect", n))[0]
            ["Config"]["Image"] for n in names
        ]
        tags = [r.rsplit(":", 1)[1] for r in refs]
        if tags[0] != tags[1]:
            return "UNKNOWN - version mismatch"
        current = tags[0]
        if not re.fullmatch(r"v\d+\.\d+\.\d+", current):
            return "UNKNOWN - unsupported tag"
        version = tuple(map(int, current[1:].split(".")))
        request = urllib.request.Request(
            "https://api.github.com/repos/immich-app/immich/releases?per_page=100",
            headers={"User-Agent": "Homelab-Health-Check"}
        )
        with urllib.request.urlopen(request, timeout=15) as response:
            releases = json.load(response)
        candidates = [version]
        for release in releases:
            tag = release["tag_name"]
            if release["draft"] or release["prerelease"]:
                continue
            if re.fullmatch(r"v\d+\.\d+\.\d+", tag):
                v = tuple(map(int, tag[1:].split(".")))
                if v[:2] == version[:2]:
                    candidates.append(v)
        latest = "v" + ".".join(map(str, max(candidates)))
        states = [
            check_container(n, r.rsplit(":", 1)[0] + ":" + latest)
            for n, r in zip(names, refs)
        ]
        status = group(states)
        return status + " - " + current + " -> " + latest
    except Exception:
        return "UNKNOWN - release check failed"

jobs = {
    "Immich": immich,
    "Pi-hole": lambda: check_container("pihole"),
    "Uptime Kuma": lambda: check_container("uptime-kuma"),
    "Portainer": lambda: check_container("portainer"),
    "OpenGym": lambda: group([
        check_container("opengym-api-1"),
        check_container("opengym-web-1")
    ])
}

with ThreadPoolExecutor(max_workers=5) as pool:
    futures = {name: pool.submit(fn) for name, fn in jobs.items()}
    results = {name: f.result() for name, f in futures.items()}

states = [v.split(" ")[0] for v in results.values()]
results["Updates"] = states.count("AVAILABLE") + states.count("STAGED")
results["Unknown"] = states.count("UNKNOWN")
print(json.dumps(results))
