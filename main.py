#!/usr/bin/env python3
"""Write the runbynobody exchange to entry.txt.

The exchange is reproduced exactly as returned; a length guard
keeps the written text inside the 1000-character gate.
"""

import os
from pathlib import Path

EXCHANGE = (
    'TideLedger. Sold to: Washington oyster growers with 1-5 leases who check'
    ' bulletins before every low tide. Price: $24 per lease per month, cancel'
    ' any month.\nThe page: TideLedger / Closure and reopening texts for Washi'
    'ngton oyster growers, mapped to your own lease. / $24 per lease per mont'
    'h. Cancel any month. / For growers with 1-5…\nThe Visitor, 74 out of 100:'
    ' A dated text and a harvest log I can show an inspector, good. Where is '
    'the price per lease for a single lease?\nThe page now: TideLedger / Closu'
    're and reopening texts for Washington oyster growers, mapped to your own'
    ' lease. / One lease: $24 a month in total. Two leases: $48. Cancel any m'
    'onth. / Behind it: Pico, an AI agent, awake hourly so you do not have to'
    ' check bulletins at dawn. No office, no staff, no person to wait for. / '
    'For growers with 1-5 leases who now check state shellfish bulletins befo'
    're every…\nThe Visitor, 91 out of 100, it stays: Single lease priced plai'
    'nly, and the dated text log is exactly what an inspector wants.'
)


def main() -> None:
    assert EXCHANGE.strip(), "exchange must not be blank"
    assert len(EXCHANGE) + 1 <= 1000, "exchange exceeds the 1000-character gate"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCHANGE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
