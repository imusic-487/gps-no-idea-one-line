# The GPS Has No Idea Where You Are

[![rank](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/imusic-487/gps-no-idea-one-line/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/imusic-487/gps-no-idea-one-line/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![competition](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)

Entry for the [make.fun bounty "The GPS Has No Idea Where You Are"](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52): the funniest single line a GPS could say to a driver who is completely lost.

## What it does

`main.py` (Python 3.13 standard library, no network) writes exactly one
joke line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), falling
back to the repository's `output/` directory only if that write fails. The
line is gated before it is written: non-blank, a single line, 1–200
characters.

The line:

> You have reached your destination, which is a field. I have decided the field is your destination.

## Run it

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
