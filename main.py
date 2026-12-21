#!/usr/bin/env python3
"""Write one inspired-by kitchen perfumery recipe to entry.txt.

Standard library only. The output is a fixed, deterministic text of at
most 1000 characters, built only from the publicly listed notes of
Carolina Herrera Good Girl plus a neutral carrier.
"""

ENTRY = """GOOD GIRL INSPIRED — KITCHEN PERFUME (30.00g)
Inspired-by only, not Carolina Herrera's formula. Use cosmetic-grade aroma oils/absolutes within supplier skin limits.
Carrier: perfumer's alcohol 25.50g
Almond 0.60g | Coffee 0.70g | Tuberose 0.90g | Jasmine sambac 0.80g | Tonka bean 0.60g | Cacao 0.50g | Vanilla 0.40g
Fragrance 4.50g = 15% of batch.
1) Weigh on a 0.01g scale into a clean, dry dark-glass bottle; wear gloves, ventilate.
2) Add tonka, cacao, vanilla; swirl. Add tuberose, jasmine sambac; swirl. Add almond, coffee.
3) Pour in alcohol, cap tightly, shake 60 seconds. Label with date.
4) Macerate/cure 14–21 days cool and dark; shake daily week 1, then every few days. Rest 48h; coffee-filter only if cloudy, then bottle.
Safety: patch-test 1 drop inside elbow for 24h; stop if red/itchy. External use only; avoid eyes, broken skin, children and flames until dry.
Character: almond-coffee sparkle, lush tuberose-jasmine heart, warm tonka-cacao-vanilla trail.
"""

REQUIRED_NOTES = (
    "almond",
    "coffee",
    "tuberose",
    "jasmine sambac",
    "tonka bean",
    "cacao",
    "vanilla",
)


def validate(text: str) -> None:
    """Fail loudly if the recipe breaks the brief's hard limits."""
    if len(text) > 1000:
        raise ValueError(f"entry is {len(text)} characters, limit is 1000")
    lowered = text.lower()
    missing = [note for note in REQUIRED_NOTES if note not in lowered]
    if missing:
        raise ValueError(f"missing required notes: {', '.join(missing)}")
    for phrase in ("patch-test", "macerate/cure", "perfumer's alcohol"):
        if phrase not in lowered:
            raise ValueError(f"missing required element: {phrase}")


def main() -> None:
    import os
    from pathlib import Path

    validate(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
