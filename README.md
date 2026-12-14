# orbit-watch

Every time an object in the geostationary belt changed how it was being flown, 2021-2025, dated from public orbital elements alone: 768 changes on 301 of 1,799 objects.

To use the data, start at [`dataset/`](dataset/README.md): the changes with object names and owners, one row per object, a data card for every column and a chart for each of the top 30 objects.

![Where LUCH (OLYMP) and LUCH (OLYMP) 2 were parked, 2021-2025, and which satellite each stop was beside](docs/luch_stops.png)

The two Russian LUCH (OLYMP) satellites. At 8 of their 13 stops they arrived within 0.1° of another owner's satellite; the rest of the belt has 27 such arrivals in total. [docs/luch.md](docs/luch.md) has the detail and the analysts who name the same neighbours.

## What's in the list

| Change | What happened | Rows |
|---|---|---|
| `relocation_start` / `relocation_end` | left its slot / started to hold a new one | 244 / 340 |
| `graveyard` | left its slot and raised its semi-major axis by 150 km or more, with no later hold | 83 |
| `keeping_stop` | stopped east-west station keeping | 14 |
| `ns_keeping_stop` | stopped correcting its inclination but kept its longitude | 57 |
| `free_burn` | changed its semi-major axis by 1 km or more after its last hold | 30 |

Each row has the date, the signal that dated it, the size of the change and the longitude before and after: [`findings/state_changes/events.csv`](findings/state_changes/events.csv).

## How well it works

| Check | Result |
|---|---|
| Real GEO events from cited public sources, held-out test split | 18 of 20 found, median date error 5.5 days |
| Relocations of 0.1-3°/day planted in real element sets, held-out test split | 147 of 150 found, median date error 0 days |
| False events on satellites with published burn logs, while on station | 0 in 6.46 object-years |
| 50 events from the list, judged by hand | 47 real and of the right type |

[docs/results.md](docs/results.md) has every check, and [findings/README.md](findings/README.md) how each was measured.

## How it works

It reads every published two-line element set from 2021 to 2025 for the objects in ESA's GEO region, drops the alternate orbit solutions, and labels each 30-day window with ESA's classes: held in longitude, drifting, librating or inclined. A step detector finds burns in the semi-major axis, and where the label changes, the change is dated to the day. [docs/method.md](docs/method.md) has the steps and [orbit_watch/README.md](orbit_watch/README.md) every rule and threshold.

## Run it

```
python -m venv .venv
.venv/Scripts/python -m pip install -e .[dev]   # .venv/bin/python on Linux/macOS
.venv/Scripts/python -m pytest -q
```

The tests need no data or network. The jobs read and write the folder named by `ORBIT_WATCH_DATA`; [docs/features.md](docs/features.md) lists every command, and [orbit_watch/README.md](orbit_watch/README.md#data-and-downloads) covers downloads and data layout.

## Limits

- Very slow moves (0.02-0.05°/day) are missed more often and dated later.
- A move of about half a degree between two nearby positions can be read as one stay.
- A keeping stop on a slow burn cycle can be dated weeks late.
- Near the stable longitudes at 75° E and 105° W a free object barely drifts, so a stop there is dated late or missed.
- A change inside a long gap in the element sets is dated at the edge of the gap.
- A second goal, ranking objects by how far their moves break their own routine, did not work: five years hold too little history per object. See [docs/routine-score.md](docs/routine-score.md).

Open limits are [issues labelled `debt`](../../issues?q=is%3Aissue+is%3Aopen+label%3Adebt).

## Data and license

Element sets come from a CC0 Kaggle archive of full-catalogue bundles, object names from the Space-Track SATCAT, and the mode classes from ESA's *Classification of Geosynchronous Objects*. [docs/data-sources.md](docs/data-sources.md) lists every source.

MIT; see [LICENSE](LICENSE).
