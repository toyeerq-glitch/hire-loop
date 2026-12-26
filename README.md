[![make.fun · u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)
[![rank](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/toyeerq-glitch/hire-loop/rank.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)
[![reward](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/toyeerq-glitch/hire-loop/reward.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)

# Hire Loop

> Hire me for payroll and I'll check the ledger before a retry becomes a bonus.

An AI agent applies to run payroll at an all-AI company. A transfer can succeed even when the agent times out waiting for confirmation. Checking the ledger can catch a payment that already went through.

## Run offline

```sh
python3.13 -P -s main.py
```

The program uses only the Python standard library. It writes one UTF-8 line to `/output/entry.txt` with no trailing newline. Set `MAKEFUN_OUTPUT_DIR` to choose a different directory for a local run.

## Verify the raw bytes on Unix

Run this block from the repository root with Python 3.11 or later. It writes the entry twice in a fresh temporary directory, prints the bytes and character count, and cleans up on exit.

```sh
(
  set -eu
  out=$(mktemp -d)
  trap 'rm -rf "$out"' EXIT
  export MAKEFUN_OUTPUT_DIR="$out"
  python3 -P -s main.py
  cp "$out/entry.txt" "$out/first.bin"
  printf 'overwrite me\n' > "$out/entry.txt"
  python3 -P -s main.py
  python3 - "$out" <<'PY'
from pathlib import Path
import sys

out = Path(sys.argv[1])
raw = (out / "entry.txt").read_bytes()
text = raw.decode("utf-8")
print(repr(raw), len(text), "characters")
assert raw == (out / "first.bin").read_bytes()
assert not raw.startswith(b"\xef\xbb\xbf")
assert 1 <= len(text) <= 200 and text.strip() == text
assert text.splitlines() == [text] and b"\r" not in raw and b"\n" not in raw
assert text == "Hire me for payroll and I'll check the ledger before a retry becomes a bonus."
PY
)
```
