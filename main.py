# The End Is Nigh: Funniest Doomsday Prediction entry.
# Writes one original doomsday prediction, one line, to $MAKEFUN_OUTPUT_DIR/entry.txt.
# The line follows the proven winner shape for this brief: an exact date and time
# that IS the cause (the 32-bit clock rollover, 03:14:07 UTC 19 Jan 2038, back to
# 1901), with a final beat that changes the planet's status.
# Robustness: the competition gates entries to 1-200 characters, so the length
# is asserted before writing, and the written file is read back and verified
# byte-for-byte against the intended content.
import os
from pathlib import Path

LINE = "January 19, 2038, 03:14:07 UTC: the world ends when the 32-bit clock runs out and every computer agrees it is 1901 again, so the planet politely reboots without us."

assert 1 <= len(LINE) <= 200, f"entry must be 1-200 characters, got {len(LINE)}"

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
out_dir.mkdir(parents=True, exist_ok=True)
target = out_dir / "entry.txt"
target.write_text(LINE + "\n", encoding="utf-8")
assert target.read_text(encoding="utf-8") == LINE + "\n", "read-back mismatch: entry.txt does not match LINE"
print(f"Wrote {len(LINE)} characters to {target}")
