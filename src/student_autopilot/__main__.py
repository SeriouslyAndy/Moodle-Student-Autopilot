"""Command line: python -m student_autopilot {scrape,process,bot}"""

import argparse
from pathlib import Path

from . import config, storage


def main() -> None:
    parser = argparse.ArgumentParser(prog="student-autopilot")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("scrape", help="collect assignments from Moodle")
    process_cmd = commands.add_parser("process", help="clean the collected data")
    process_cmd.add_argument("--raw", type=Path, default=config.RAW_PATH, help="input JSON file")
    commands.add_parser("bot", help="run the Discord bot")
    args = parser.parse_args()

    # Imported here so each stage runs without loading the others.
    if args.command == "scrape":
        from .rpa.moodle import scrape

        records = scrape()
        storage.write_json(config.RAW_PATH, records)
        print(f"Saved {len(records)} raw records to {config.RAW_PATH}")
    elif args.command == "process":
        from .processing.clean import process

        if not args.raw.exists():
            raise SystemExit(f"{args.raw} not found. Run scrape first, or pass --raw.")
        assignments = process(storage.read_json(args.raw))
        storage.save_assignments(config.CLEAN_PATH, assignments)
        print(f"Saved {len(assignments)} assignments to {config.CLEAN_PATH}")
    else:
        from .bot.client import run

        run()


if __name__ == "__main__":
    main()
