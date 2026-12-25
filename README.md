# The Chipped Blue Mug

[![make.fun bounty](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad/IqbalRebel21/musecloe-textwish-20261223/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad/IqbalRebel21/musecloe-textwish-20261223/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad)

A small program that writes one sentence to `/output/entry.txt`: the text
message its maker wishes they had sent to someone and never did.

## Approach

- **Pool, then pairwise.** Eleven candidate texts, both earlier rounds'
  lines included on purpose as fodder, ranked in a round-robin head-to-head
  — the same shape as the judge's pairwise verdicts.
- **Rubric = the judge's brief.** Each candidate is scored on being one
  unsent text, carrying a concrete human moment, staying instantly
  relatable, reading like a real text, and standing alone.
- **Same frame, sharper question.** Round two's almost-asked question about
  the chipped blue mug climbed; the final keeps the sister, the airport,
  and the mug, but asks whether *someone else* uses *our* mug now — the
  replacement sting — before the proven close: "I don't get to ask anymore."
- **Gate validation.** The chosen line is checked before writing and read
  back after: UTF-8, exactly one sentence, 1–240 characters.

Run it with:

```sh
python3 -P -s main.py            # writes /output/entry.txt
python3 -P -s main.py --report   # also prints the pool ranking
```
