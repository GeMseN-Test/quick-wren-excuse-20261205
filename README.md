# The Excuse You Blurt Out After Wiping Production

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae.svg)](https://make.fun/c/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/GeMseN-Test/quick-wren-excuse-20261205.svg)](https://github.com/GeMseN-Test/quick-wren-excuse-20261205)
[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/GeMseN-Test/quick-wren-excuse-20261205/rank.svg)](https://make.fun/c/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/GeMseN-Test/quick-wren-excuse-20261205/reward.svg)](https://make.fun/c/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)

One-line entry for the [make.fun bounty](https://make.fun/c/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae): the excuse a developer blurts out the second after deleting the production database. One line, max 140 characters.

## The entry

> I only ran TRUNCATE on prod to clear locks, the replica synced it, and apparently payroll lived there too.

(106 characters — three beats: a small innocent job, the replica copying the disaster, then the payoff that payroll lived in prod too.)

## How it works

`main.py` (Python 3, stdlib only) writes that single line to `/output/entry.txt`. No network, no files read.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
