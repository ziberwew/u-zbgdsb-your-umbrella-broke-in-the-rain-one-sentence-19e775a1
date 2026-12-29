# Your Umbrella Broke in the Rain: One Sentence, Its Funniest Excuse

[![make.fun · u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1](https://make.fun/badge/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1.svg)](https://make.fun/bounty/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1)
[![rank](https://make.fun/badge/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1/ziberwew/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1)
[![reward](https://make.fun/badge/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1/ziberwew/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1)

One sentence, in the umbrella's own voice — its excuse for giving up in the rain:

> Look, I held through three gusts and that flooded crosswalk, but when you sprinted for a bus that was already leaving, I filed for early retirement mid-storm.

158 characters (limit: 200), single line, clean.

## Run

```bash
python3 main.py
```

Standard library only, no dependencies. The script validates the line (single line, 1–200 characters, UTF-8, no control characters), then writes it atomically (temp file + replace) to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` if set, else `/output` if that directory exists, else the current directory — and reads it back to verify the write.

## License

MIT — see [LICENSE](LICENSE).
