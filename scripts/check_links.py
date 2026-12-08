"""Check Markdown targets; optionally probe external URLs for missing pages."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import re
from urllib.error import HTTPError, URLError
from urllib.parse import unquote, urlsplit
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\]\(([^)]+)\)")


def local_errors():
    errors = []
    external = set()
    for page in ROOT.rglob("*.md"):
        for target in LINK.findall(page.read_text(encoding="utf-8")):
            if target.startswith("https://"):
                external.add(target)
            elif target.startswith("#"):
                continue
            elif urlsplit(target).scheme:
                errors.append(f"{page.relative_to(ROOT)}: unsupported URL: {target}")
            else:
                path = unquote(target.split("#", 1)[0])
                if path and not (page.parent / path).exists():
                    errors.append(f"{page.relative_to(ROOT)}: missing target: {target}")
    return errors, external


def probe(url):
    headers = {"User-Agent": "quantum-developer-resources-link-check/1.0"}
    for method in ("HEAD", "GET"):
        try:
            with urlopen(Request(url, headers=headers, method=method), timeout=12) as response:
                return url, response.status, None
        except HTTPError as exc:
            if method == "HEAD":
                continue  # Some sites do not implement HEAD correctly.
            return url, exc.code, None
        except (URLError, TimeoutError) as exc:
            return url, None, str(exc)
    return url, None, "no response"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--external", action="store_true", help="also check external HTTPS links")
    args = parser.parse_args()
    errors, external = local_errors()
    for error in errors:
        print("ERROR:", error)
    print(f"Local Markdown targets: {'PASS' if not errors else 'FAIL'}; {len(external)} unique HTTPS links")

    if args.external:
        with ThreadPoolExecutor(max_workers=6) as pool:
            results = sorted(pool.map(probe, external))
        for url, status, error in results:
            if status in (404, 410):
                errors.append(f"{status}: {url}")
                print("ERROR:", errors[-1])
            elif error or status is None or status >= 400:
                print(f"WARNING: could not verify {url}: {error or status}")
        print(f"External URLs probed: {len(results)}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
