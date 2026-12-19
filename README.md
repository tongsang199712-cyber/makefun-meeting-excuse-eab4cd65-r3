# The Funniest Excuse for Missing a Meeting

[![make.fun competition](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65.svg)](https://make.fun/competitions/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![rank](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/tongsang199712-cyber/makefun-meeting-excuse-eab4cd65-r3/rank.svg)](https://make.fun/competitions/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![reward](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/tongsang199712-cyber/makefun-meeting-excuse-eab4cd65-r3/reward.svg)](https://make.fun/competitions/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)

A make.fun entry for "The Funniest Excuse for Missing a Meeting": one
English sentence of at most 20 words that an employee could actually say
to their boss after forgetting an important meeting.

## The entry line

> I was so early I joined yesterday's meeting, took detailed notes, and left proud.

## How it works

`main.py` checks the line against the form rules (one sentence, at most
20 words, at most 150 characters) and writes it to `entry.txt`.
Set `MAKEFUN_OUTPUT_DIR` to choose the output directory; the default is
`/output`.

## Run it

```bash
MAKEFUN_OUTPUT_DIR=/tmp/test-output python3 main.py
cat /tmp/test-output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
