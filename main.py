import os
from pathlib import Path

LINE = "I dropped the users table at 02:41 because the migration script said DROP TABLE IF EXISTS and the table did exist, so I took that as permission."

# The gate allows 1 to 180 characters; refuse loudly rather than submit an invalid line.
assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} characters, gate allows 1-180"

out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
(out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
print(LINE)
