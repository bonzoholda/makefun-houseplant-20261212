# The Houseplant's Long Memory

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/bonzoholda/makefun-houseplant-20261212/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/bonzoholda/makefun-houseplant-20261212/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)

A neglected houseplant leaves one line for the person who forgot to
water it. The plant does not shout. Plants that have waited this long
have moved past shouting into record-keeping, and the record here is
devastating precisely because it is so courteous: please don't worry,
the soil only cracked on Tuesday, and the view since then has been
lovely — a clear view of you watering the plastic fern beside me.
Twice.

> Please don't worry about me: my soil cracked Tuesday, giving me a lovely clear view of you watering the plastic fern beside me, twice.

The line is 134 characters against the 200-character cap — the plant
has had weeks to compose it, and it shows in what was left out. The cracked
soil is the one concrete detail of plant life, dated like an entry in
a ledger the owner never knew was being kept. The plastic fern does
the cutting: the owner did not forget how to water, or even forget to
water — they watered, attentively, a plant that cannot die, in full
view of the one that can. "Twice" is the plant's whole memory in a
single word, and it explains nothing, because it does not have to.

## How it works

`main.py` imports only `os`, makes sure `/output` exists, and writes
the fixed line to `/output/entry.txt` in UTF-8. It reads nothing and
rolls no dice: every run produces byte-for-byte the same file, so the
judged text is exactly the sentence quoted above.

Run it locally with:

```bash
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
