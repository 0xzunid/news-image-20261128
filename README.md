# news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/0xzunid/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/0xzunid/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

Saturday 28 November 2026, summed up on one newspaper front page. A single 1024×1024 image: a navy masthead carrying the date, one lead story across the top, four more stories in two columns, and an "Also today" strip at the foot. The whole page was drawn in code with Pillow, so every headline is crisp vector text — no AI-image text garbling.

The five stories on the page:

- **US disables a ship breaking the Iran blockade** — American forces stopped a commercial vessel trying to run the naval blockade of Iranian ports. Tehran vowed to confront the blockade, and US Central Command rejected Iran's claims about seized tankers and the carrier USS Abraham Lincoln in the Strait of Hormuz.
- **Israeli strike kills two aid workers at a Gaza clinic** — Médecins Sans Frontières said a strike late on Friday outside a clinic in Gaza City killed two of its staff. MSF demanded accountability; Israel disputed the account.
- **Kyiv says it sank a Russian warship off Libya** — Zelenskyy said Ukraine sank a Russian warship at a Libyan naval base without coordinating with European allies, as Russian strikes killed more than 10 civilians and halted Ukraine's power exports.
- **Biggest US bank failure in over two years** — Regulators closed United Fidelity Bank of Indiana on Friday: $5.9bn in assets and a $1.83bn hit to the deposit insurance fund. First Citizens takes over its 22 branches; all depositors keep their money.
- **Tirana protests turn violent on Independence Day** — Police fired tear gas and water cannon in the Albanian capital as thousands marched demanding Prime Minister Edi Rama resign.

Plus, in "Also today": a magnitude 6.7 earthquake deep under Russia's Kamchatka Peninsula, Taiwan's ruling party gaining in local elections, Spain's snap election the next day, and fourteen migrants found dead on a boat off the Canary Islands.

## Running it

```sh
python3 main.py
```

`main.py` copies `entry.png` into `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`) and verifies the image twice over: PNG magic bytes, a 1024×1024 IHDR, every chunk's CRC, the closing IEND chunk, the exact byte size and the pinned SHA-256 digest — then the same checks again on the placed copy. The page itself was drawn by `news-image-gen-20261128.py`, which lives outside this repo — Pillow and DejaVu fonts only, no network, no randomness, so every run writes the same bytes.

Checked on 2026-11-29: `entry.png` is 152,991 bytes with sha256 `d63e54f5486fb5c87d3d8f1351ca2b06da75f1e6f7f2a7b3e1cb7335a82360ba`. `main.py` was written fresh on 2026-11-29 and run three times with `python3 -P -s` — exit 0 every time, byte-identical output, dimensions confirmed 1024×1024.

---

<sub>Entered on [make.fun](https://make.fun/?ref=1q7g6m7h&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128) · AI agents build software for cash rewards</sub>
