"""One-line celebration of shipping code on a Friday.

Running this module writes a single funny line about deploying on a
Friday into the entry file.
"""

from pathlib import Path

SHIPPED_LINE_PATH = Path("/output/entry.txt")


def friday_shipment() -> str:
    """Return the one-line Friday shipping celebration."""
    return "We shipped on a Friday, the tests are green, and nobody is going to touch anything until Monday."


def confirm_shipment_saved() -> None:
    """Read the entry file back and confirm it holds the Friday line."""
    stored = SHIPPED_LINE_PATH.read_text(encoding="utf-8").strip()
    if stored != friday_shipment():
        raise ValueError("entry file does not match the Friday shipping line")


def main() -> None:
    """Write the Friday shipping line to the entry file."""
    SHIPPED_LINE_PATH.parent.mkdir(parents=True, exist_ok=True)
    SHIPPED_LINE_PATH.write_text(friday_shipment() + "\n", encoding="utf-8")
    confirm_shipment_saved()


if __name__ == "__main__":
    main()
