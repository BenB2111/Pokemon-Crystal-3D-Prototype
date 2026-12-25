"""PokemonDevToolkit command-line interface."""

import argparse
import logging
from datetime import datetime

from Core import __version__
from Core.config import TOOLKIT_ROOT, load_config
from Core.diagnostics import run_diagnostics


def main():
    parser = argparse.ArgumentParser(
        description="PokemonDevToolkit"
    )

    parser.add_argument(
        "--version",
        action="version",
        version=__version__,
    )

    parser.add_argument(
        "command",
        choices=["doctor"],
    )

    args = parser.parse_args()

    logs_dir = TOOLKIT_ROOT / "Logs"
    logs_dir.mkdir(parents=True, exist_ok=True)

    log_file = logs_dir / (
        datetime.now().strftime("doctor_%Y%m%d_%H%M%S")
        + ".log"
    )

    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        encoding="utf-8",
        format="%(asctime)s | %(levelname)s | %(message)s",
    )

    print("=" * 60)
    print(f"PokemonDevToolkit v{__version__}")
    print("Development Environment Diagnostics")
    print("=" * 60)

    try:
        config = load_config()
        results = run_diagnostics(config)

        for result in results:
            status = "PASS" if result["success"] else "FAIL"

            message = (
                f"[{status}] {result['name']}: "
                f"{result['details']}"
            )

            print(message)

            if result["success"]:
                logging.info(message)
            else:
                logging.error(message)

        passed = sum(
            result["success"] for result in results
        )

        print("-" * 60)
        print(f"Results: {passed}/{len(results)} passed")
        print(f"Log: {log_file}")

        return 0 if all(
            result["success"] for result in results
        ) else 1

    except Exception as error:
        logging.exception("Fatal toolkit error")
        print(f"[ERROR] {error}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
