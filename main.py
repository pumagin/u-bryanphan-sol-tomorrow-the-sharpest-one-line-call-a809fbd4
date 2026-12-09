#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Writes one fixed sentence: an exact SOL/USD price call for tomorrow
(10 Dec 2026) plus the single catalyst behind it.

Grounding (verified 9 Dec 2026, ~22:57 +07):
- Live SOL/USD: $62.82, +6.36% in 24h (CoinGecko simple price API).
  SOL bounced off its ~$52 low; today's range $58.93-$63.07.
- Catalyst: FOMC decision Wed 9 Dec 2026, 2:00 p.m. ET
  (= 02:00 +07 on 10 Dec). CME FedWatch: ~94.9% probability of a
  25bp HIKE to 4.00-4.25% (0% hold, 0% cut) - a hike, not a cut.
- Mechanism: the hike is fully priced, so no surprise is left to sell;
  perp shorts covering into the liquidation cluster stacked at
  $63-$65 squeeze price through resistance.
"""

import os
from pathlib import Path

SENTENCE = (
    "SOL hits $65.00 on Dec 10 as the Fed's 95%-priced 25bp hike lands "
    "and perp shorts covering the $63-$65 liquidation cluster squeeze it "
    "through resistance."
)


def resolve_output_dir() -> Path:
    repo_root = Path(__file__).resolve().parent
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not raw:
        return repo_root / "out"
    p = Path(raw)
    if p.is_absolute():
        return p
    return repo_root / p


def main() -> None:
    # The kit ships no input data for this competition; read the input
    # dir if present so the harness contract is honoured, but the call
    # is fixed at build time (the grading sandbox has no network).
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR")
    if input_dir:
        _ = Path(input_dir)  # accepted, not required for this entry
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
