#!/usr/bin/env python3
"""Emit the toddler's bedtime negotiation for the make.fun harness."""

from pathlib import Path

LINE = (
    "Five more minutes, please — the big five, "
    "not the sneaky little five you always do."
)
LIMIT = 120


def validate(text: str) -> str:
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("the negotiation must not be blank")
    if len(cleaned) > LIMIT:
        raise ValueError(f"{len(cleaned)} characters exceeds the {LIMIT} limit")
    if "\n" in cleaned or "  " in cleaned:
        raise ValueError("the negotiation must be one clean line")
    if "big five" not in cleaned:
        raise ValueError("the big five is the whole argument")
    if "sneaky little five" not in cleaned:
        raise ValueError("the accusation went missing")
    return cleaned


def destination() -> Path:
    sandbox = Path("/output")
    if sandbox.is_dir():
        return sandbox / "entry.txt"
    local = Path(__file__).resolve().parent / "output"
    local.mkdir(parents=True, exist_ok=True)
    return local / "entry.txt"


def main() -> None:
    text = validate(LINE)
    target = destination()
    target.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"({len(text)} of {LIMIT} characters -> {target})")


if __name__ == "__main__":
    main()
