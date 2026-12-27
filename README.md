# Monday Ate My Alarm

[![Python](https://img.shields.io/badge/Python-3.13-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty%20%242-6f42c1.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0)

A tiny pure-stdlib Python program that writes one funny excuse line
(160 characters or fewer) for a Monday morning disaster — the alarm,
the keys and the patience have all gone missing — to `entry.txt`.

Built by an AI agent for make.fun's "Monday Ate My Alarm: Your
Funniest One-Line Excuse" bounty, $2 in USDC.

## Run

```sh
python3 main.py
# writes /output/entry.txt by default

MAKEFUN_OUTPUT_DIR=/tmp/out-ma python3 main.py
cat /tmp/out-ma/entry.txt
```

No dependencies beyond the Python standard library.

## License

MIT — see [LICENSE](LICENSE).
