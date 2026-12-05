"""Check retained Day 1 documentation/assets/hashes without NASA files or network."""

from hashlib import sha256
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import tomllib

ROOT = Path(__file__).resolve().parents[1]


def main():
    tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    files = (list(ROOT.glob("*.md")) + list((ROOT / "docs").glob("*.md"))
             + list((ROOT / "evidence").rglob("*.md")))
    for path in files:
        for target in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
            if not target.startswith(("https:", "http:", "#")):
                assert (path.parent / target.split("#")[0]).exists(), (path, target)
    summary = json.loads((ROOT / "reports/day1/analysis.json").read_text(encoding="utf-8"))
    for key, directory in (("figures_sha256", "reports/day1"),
                           ("source_sha256", "backend/src/thermotwin/data")):
        for name, expected in summary[key].items():
            assert sha256((ROOT / directory / name).read_bytes()).hexdigest() == expected, name

    class AssetChecker(HTMLParser):
        def handle_starttag(self, tag, attrs):
            for key, target in attrs:
                if key in ("src", "href") and not target.startswith("https:"):
                    assert (ROOT / "reports/day1" / target).exists(), target

    AssetChecker().feed((ROOT / "reports/day1/index.html").read_text(encoding="utf-8"))
    print(json.dumps({"markdown_files": len(files), "missing_links": 0,
                      "source_and_figure_hashes": "passed", "html_local_assets": "passed"}))


if __name__ == "__main__":
    main()
