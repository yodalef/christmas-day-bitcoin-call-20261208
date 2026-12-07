# Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast
# A short Bitcoin outlook ending with a Christmas Day price call.
# Price basis: BTC near $46,600 on 7 Dec 2026, rebounding from the $40,833 low.
# Range and confidence are stated so the call can be checked on 25 December.
import os

TEXT = "My Christmas Day call: BTC closes 25 December at $48,000, in a $44,000-$52,000 range, with 55% confidence. The flush to $40,833 is done: buyers stepped in above $43,000, the weekly candle closed at $46,390, and the rebound held above $45,800 into Monday. The quantum-scare selling looks exhausted, and the Fed decision this week is the next catalyst. Falsification: a daily close below $43,000 before 25 December voids this call."
LIMIT = 800

def entry():
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry text is {len(text)} chars, over limit {LIMIT}"
    return text

def main():
    text = entry()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()
