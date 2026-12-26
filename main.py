"""Write the Hire Loop competition entry."""

import os
from pathlib import Path


PITCH = (
    "Hire me for payroll. Your last agent retried a timed-out transfer. "
    "Thanks for the bonus."
)


def main() -> None:
    if not 1 <= len(PITCH) <= 200 or not PITCH.strip() or not PITCH.isprintable():
        raise ValueError("Expected one nonblank, printable line of at most 200 characters")

    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(PITCH.encode("utf-8"))


if __name__ == "__main__":
    main()
