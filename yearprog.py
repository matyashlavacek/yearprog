"""yearprog - show how far through the year we are."""

import argparse
import shutil
import sys
from datetime import datetime

__version__ = "0.1.0"


def year_progress(now: datetime) -> float:
    start = datetime(now.year, 1, 1, tzinfo=now.tzinfo)
    end = datetime(now.year + 1, 1, 1, tzinfo=now.tzinfo)
    return (now - start) / (end - start)


def bar(fraction: float, width: int) -> str:
    filled = round(fraction * width)
    return "▓" * filled + "░" * (width - filled)


def main() -> None:
    parser = argparse.ArgumentParser(description="Show how far through the year we are.")
    parser.add_argument("-w", "--width", type=int, help="bar width (default: fit terminal)")
    parser.add_argument("-p", "--plain", action="store_true", help="print only the percentage")
    parser.add_argument("-V", "--version", action="version", version=f"%(prog)s {__version__}")
    args = parser.parse_args()

    now = datetime.now().astimezone()
    fraction = year_progress(now)
    percent = f"{fraction * 100:.1f}%"

    if args.plain:
        print(percent)
        return

    width = args.width or max(10, min(40, shutil.get_terminal_size().columns - 15))
    if width < 1:
        sys.exit("yearprog: width must be positive")
    print(f"{now.year} {bar(fraction, width)} {percent}")


if __name__ == "__main__":
    main()
