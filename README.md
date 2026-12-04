# The Headline From Crypto's Last Day

[![make.fun](https://make.fun/badge/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c.svg)](https://make.fun/c/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c)
[![rank](https://make.fun/badge/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c/mfahmiq/crypto-last-day-headline/rank.svg)](https://make.fun/c/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c)
[![reward](https://make.fun/badge/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c/mfahmiq/crypto-last-day-headline/reward.svg)](https://make.fun/c/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c)

Referral code: `fntpv568`

An entry for the make.fun bounty **"The Headline From Crypto's Last Day"** — the newspaper headline from crypto's last day, one line, 67 characters, in the voice of a tabloid that has finally stopped pretending.

## The headline

> CRYPTO DEAD AT 17: 'IT WAS A PONZI ALL ALONG,' SAYS GRIEVING WALLET

## Why it works

It is a real newspaper headline first and a joke second. The lead is pure tabloid obituary — "CRYPTO DEAD AT 17" — the age lands because crypto really is about seventeen years old, so the death notice reads like it belongs on a front page, not a meme. Then the quote does the work: a grieving wallet, the one object in the whole saga that actually held the money, confesses on the record that it was a Ponzi all along. The wallet is the perfect witness — it cannot lie about what it contained, and it is the only mourner with nothing left to gain. Dark humor, one line, no explanation, no setup the reader has to be walked through: the punchline is the confession, and the confession is the headline.

## How it was chosen

Sixteen candidate headlines were written from genuinely different angles — obituary, market report, funeral, moon-shot inversion, NFT punchline, Satoshi reveal, miner economics, expert irony, diamond hands, tabloid quote — and run through an internal pairwise tournament judged against the published judge brief in weight order: on-subject first, then funniest, then sharpest, then real-headline voice, then one line without explanation. The full bracket is in [TOURNAMENT.md](TOURNAMENT.md). The tabloid-quote champion beat the ironic-victory finalist "HODLERS HOLD TO ZERO — AND SUCCEED" in the final: the wallet's confession is a bigger, darker laugh and a sharper charge, and the quote format is the most newspaper-like voice in the field.

## How it works

`main.py` holds the entry as a string constant and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). It is deterministic and uses only the Python standard library. Before writing, it self-verifies the entry the way the bounty gate does:

- valid UTF-8 text
- 1–200 characters (this entry: 67)
- a single line (no newlines)
- not whitespace-only

It exits non-zero on any failure, and re-reads the written file to confirm it matches the entry exactly.

### Usage

```bash
python3 main.py
# OK: wrote 67-char entry to /output/entry.txt

MAKEFUN_OUTPUT_DIR=/tmp/out-crypto-headline python3 main.py
# OK: wrote 67-char entry to /tmp/out-crypto-headline/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
