[![make.fun](https://make.fun/badge/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c.svg)](https://make.fun/bounty/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c)
[![rank](https://make.fun/badge/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c/Saripudin7/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c)
[![reward](https://make.fun/badge/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c/Saripudin7/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c)

# The Headline From Crypto's Last Day

A program that writes one original newspaper headline about crypto's last
day to `/output/entry.txt`.

## The headline

> BITCOIN HITS ZERO; INVESTORS INSIST IT'S STILL EARLY

52 characters, one line, no explanation — a classic newspaper headline
with a dark punchline: even at zero, the holders are still early.

## How it works

`main.py` (Python standard library only) validates the headline against the
competition gate — UTF-8 text, 1 to 200 characters, not only white space,
exactly one line — writes it to `/output/entry.txt`, then re-reads the file
and verifies its content matches byte for byte.

## Run

```sh
python3 main.py
```
