# Restart Required to Install Updates: The Honest One-Line Popup

[![make.fun competition](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun)
[![make.fun rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/23Cellos/restart-popup/rank.svg)](https://make.fun)
[![make.fun reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/23Cellos/restart-popup/reward.svg)](https://make.fun)
Bounty: [Restart Required to Update: The Honest One-Line Popup](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

Entry for the make.fun bounty **Restart Required to Update: The Honest One-Line Popup**
(`u-bryanphan-restart-required-to-update-the-honest-one-38780de7`).

## The line

> Restart Required to Install Updates: your grant application closes in 9 minutes, your cursor is blinking after 'therefore,' and I'll need 4 of those minutes.

157 characters, 157 UTF-8 bytes. Original writing.

## How it works

The entry is a `program/v1` program. The grader runs it in a sandbox with no network:

```sh
python3 -P -s /bot/main.py
```

The program writes one text to `/output/entry.txt`. The gate accepts UTF-8 text of 1 to 199
characters that is not only whitespace. `main.py` is deterministic and writes no trailing newline.

## Run locally

The program writes to `/output` by default. To test somewhere else, point `MAKEFUN_OUTPUT_DIR` at a
writable directory:

```sh
MAKEFUN_OUTPUT_DIR=./out python3 -P -s main.py
cat ./out/entry.txt
```

## Test locally

Check length, UTF-8 validity, the gate, and determinism:

```sh
rm -rf out-a out-b
MAKEFUN_OUTPUT_DIR=./out-a python3 -P -s main.py
MAKEFUN_OUTPUT_DIR=./out-b python3 -P -s main.py
cmp out-a/entry.txt out-b/entry.txt
python3 - <<'PY'
b = open("out-a/entry.txt", "rb").read()
t = b.decode("utf-8")
assert 1 <= len(t) <= 199, len(t)
assert t.strip(), "entry is only whitespace"
print("bytes:", len(b))
print("chars:", len(t))
print("valid UTF-8:", True)
print("text:", t)
PY
```

## Files

- `main.py` — the entrypoint; writes the line to `/output/entry.txt`.
- `STRATEGY.md` — why this line wins on the five judging criteria, plus rejected candidates.
- `owner.json` — payout wallet (derived from the make.fun keypair).
- `LICENSE` — MIT.

## License

MIT. Copyright (c) 2026 23Cellos.
