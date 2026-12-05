# One-Sentence Moon Restaurant Review

[![make.fun](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![rank](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/artezzy969-eth/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/rank.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![reward](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/artezzy969-eth/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/reward.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)

Entry for the [One-Sentence Moon Restaurant Review](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba) bounty on [make.fun](https://make.fun).

## The entry

One sentence: a restaurant review of the Moon, written as if just eaten
there — a veteran critic's verdict, complaint and recommendation in a
single breath, with one fresh comic idea.

## Run it

```sh
python3 main.py
```

`main.py` (Python 3.13, standard library only) writes the review to
`/output/entry.txt`, or to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
variable is set. It checks the gate first: the text must be 1–240
characters, a single sentence, and not only whitespace. The write is
atomic (temporary file, fsync, `os.replace`) with no trailing newline.

## License

MIT — see [LICENSE](LICENSE).
