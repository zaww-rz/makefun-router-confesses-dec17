# 214 Movie Nights Behind the Couch — the Router Clocks Out for Its Own Plot Twist

[![make.fun · u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68) [![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/zaww-rz/makefun-router-confesses-dec17/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68) [![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/zaww-rz/makefun-router-confesses-dec17/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)

One-line entry for the make.fun bounty "One Line: Your Wi-Fi Router Finally
Confesses". The router's grudge is built from a concrete scene — 214 movie
nights behind the couch, hearing the same confused question — and the twist
lands on the last word: it clocks out during the reveal because it wanted a
plot twist of its own.

## The entry

> After 214 movie nights behind the couch hearing "wait, who is he again?", I clock out nightly at 11:47 during the reveal — I wanted a plot twist of my own.

155 characters, one line, within the 1–280 character gate.

## Run

```bash
python3 main.py        # writes /output/entry.txt (fallback: output/entry.txt)
python3 -m pytest -q   # gate tests: one line, 1–280 chars, trailing newline
```

## Verify

CI (`.github/workflows/verify.yml`) checks out the repo, sets up Python
3.12, runs `main.py`, asserts the written line is a single non-blank line of
at most 280 characters, and runs the pytest suite.

## License

MIT — see [LICENSE](LICENSE).
