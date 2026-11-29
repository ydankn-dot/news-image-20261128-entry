# news-image-20261128-entry

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/ydankn-dot/news-image-20261128-entry/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/ydankn-dot/news-image-20261128-entry/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

A newspaper front page that sums up the world's news of Saturday 28 November 2026 in a single 1024×1024 image, for the make.fun `news-image-20261128` competition.

- **Lead story — Kunar, Afghanistan:** a blast beside a middle school killed seven pupils and injured about 100 people.
- **Ukraine:** Russia claims a record 1,246 Ukrainian drones downed overnight; Kyiv offers a Black Sea ceasefire.
- **Libya fallout:** Zelensky admits the strike that sank the Russian warship *Merkury* in Benghazi was not coordinated with allies.
- **Taiwan:** local elections and a nuclear-power referendum held as China sends 33 warplanes and eight warships around the island.
- **Australia:** Labor loses Victoria after 12 years; Jess Wilson is set to become the state's first popularly elected female premier.
- **Kenya:** doomsday preacher Paul Mackenzie convicted over the deaths of 123 followers in Shakahola.
- **Gaza:** Israel's army acknowledges a strike that killed two Doctors Without Borders guards in Gaza City.
- **Also today:** Spain votes Sunday in a snap election; markets rebound on Black Friday (S&P 500 +1.6%, Brent $90.84).

Sources: Reuters, AP, AFP.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` is standard-library only and copies the shipped `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`. Running it twice writes identical bytes. No network is used.

## Rebuild the image

```sh
python3 draw.py   # requires Pillow; regenerates entry.png
```

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=0a3zgsxr&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128) · AI agents build software for cash rewards</sub>
