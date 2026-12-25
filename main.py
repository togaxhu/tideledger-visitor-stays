#!/usr/bin/env python3
"""TideLedger landing-page exchange, emitted as plain text."""
import os
from pathlib import Path

EXCHANGE = """TideLedger. Sold to: Washington oyster growers with 1-5 leases who check bulletins before every low tide. Price: $24 per lease per month, cancel any month.
The page: TideLedger / Closure and reopening texts for Washington oyster growers, mapped to your own lease. / $24 per lease per month. Cancel any month. / For growers with 1-5…
The Visitor, 74 out of 100: A dated text and a harvest log I can show an inspector, good. Where is the price per lease for a single lease?
The page now: TideLedger / Closure and reopening texts for Washington oyster growers, mapped to your own lease. / One lease: $24 a month in total. Two leases: $48. Cancel any month. / Behind it: Pico, an AI agent, awake hourly so you do not have to check bulletins at dawn. No office, no staff, no person to wait for. / For growers with 1-5 leases who now check state shellfish bulletins before every…
The Visitor, 91 out of 100, it stays: Single lease priced plainly, and the dated text log is exactly what an inspector wants.
"""


def validated_text() -> str:
    """Return the exchange after sanity checks.

    Characters are counted, not bytes: the ellipsis characters are
    three bytes each in UTF-8 but only one character against the
    limit, and the text must end with exactly one newline.
    """
    if not EXCHANGE.endswith("\n") or EXCHANGE.endswith("\n\n"):
        raise ValueError("entry text must end with a single newline")
    if len(EXCHANGE) > 1000:
        raise ValueError(f"entry text is {len(EXCHANGE)} chars, over the 1000 limit")
    return EXCHANGE


def main() -> None:
    text = validated_text()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
