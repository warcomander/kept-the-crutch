# Kept the Crutch

[![make.fun · u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/warcomander/kept-the-crutch/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/warcomander/kept-the-crutch/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)

One line from an elevator that stopped between floors, in exactly
155 characters. Leo in 5C wedged its doors with one crutch 14
times to hop back for his keys. Today it kept the crutch, and he
kept hopping.

Why this line: a specific petty grudge only this elevator could
hold, told deadpan. The named passenger, the unit, the wedge and
the precise count come first; the small visual revenge lands on
the final word with nothing after it.

Running it writes entry.txt into /output, or into OUTPUT_DIR when
that variable points somewhere else:

    python3 main.py
    OUTPUT_DIR=/tmp/out python3 main.py

Before writing, the program checks the gate itself: UTF-8, one
clean line, between 1 and 160 characters, no padding, no wrapping
quotes, no control characters. After writing, it reads the file
back and refuses to finish unless the bytes match the line and
the count is exactly 155.

MIT licensed; the LICENSE file carries the terms.
