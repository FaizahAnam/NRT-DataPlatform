"""Command-line entry point for the NRT Data Platform."""

from __future__ import annotations

import argparse
from pathlib import Path

from nrt.config import load_config
from nrt.pipeline import Pipeline


def main() -> None:
    parser = argparse.ArgumentParser(description="NRT Data Platform CLI")
    parser.add_argument(
        "--config",
        type=Path,
        default=Path("config/config.yaml"),
        help="Path to pipeline configuration file",
    )
    parser.add_argument(
        "command",
        choices=["run", "validate"],
        help="Command to execute",
    )
    args = parser.parse_args()

    config = load_config(args.config)

    if args.command == "validate":
        print(f"Configuration valid: {config['pipeline']['name']}")
        return

    pipeline = Pipeline(config)
    pipeline.run()


if __name__ == "__main__":
    main()
