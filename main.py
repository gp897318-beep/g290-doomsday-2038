# The End Is Nigh: Funniest Doomsday Prediction entry.
# Writes one original doomsday prediction, one line, to $MAKEFUN_OUTPUT_DIR/entry.txt.
# The line follows the proven winner shape for this brief: an exact date and time
# that IS the cause (the 32-bit clock rollover, 03:14:07 UTC 19 Jan 2038, back to
# 1901), with a final beat that changes the planet's status.
import os
from pathlib import Path

LINE = "January 19, 2038, 03:14:07 UTC: the world ends when the 32-bit clock runs out and every computer agrees it is 1901 again, so the planet politely reboots without us."

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(f"Wrote {len(LINE)} characters to {out_dir / 'entry.txt'}")
