"""Local validation CLI: python -m thermotwin.data --help."""

import argparse
import json
from pathlib import Path

from thermotwin.data.cmapss import DatasetValidationError, load_cmapss
from thermotwin.data.partitions import partition_engines


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate local C-MAPSS telemetry; research only")
    parser.add_argument("path", type=Path)
    parser.add_argument("--subset", choices=["FD001", "FD002", "FD003", "FD004"], required=True)
    parser.add_argument("--split", choices=["train", "test"], required=True)
    parser.add_argument("--source-url", help="Original source; omitted metadata remains unknown")
    parser.add_argument("--acquired-at", help="Actual acquisition timestamp, if known")
    parser.add_argument("--partition", action="store_true", help="Partition training engines")
    parser.add_argument("--seed", type=int, default=17)
    parser.add_argument("--output", type=Path, help="Create a JSON manifest without overwriting files")
    args = parser.parse_args()
    try:
        dataset = load_cmapss(args.path, subset=args.subset, split=args.split,
                              source_url=args.source_url, acquired_at=args.acquired_at)
        result = {"dataset": dataset.manifest()}
        if args.partition:
            result["partition"] = partition_engines(dataset, seed=args.seed).manifest()
        encoded = json.dumps(result, indent=2, allow_nan=False) + "\n"
        if args.output:
            with args.output.open("x", encoding="utf-8") as handle:
                handle.write(encoded)
        print(encoded, end="")
    except (DatasetValidationError, OSError) as exc:
        parser.exit(2, f"error: {exc}\n")


if __name__ == "__main__":
    main()
