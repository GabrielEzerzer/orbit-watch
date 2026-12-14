# What did not work: a routine score

The second goal was to rank objects by how far their relocations break their own routine. Each
departure gets a surprise in bits: from the object's earlier stay lengths when it has three of
them, and otherwise from how rarely a held object leaves at all. The targets were set before the
first run, and the score misses most of them:

| Check | Target | Result |
|---|---|---|
| Cited relocation starts scored as off-routine | 90% | 1 of 4 |
| Planted rhythm of four moves, then one on or off it: both read right | 90% | 0.80 of the held-out trials whose last move was caught, 0.74 of all 100 |
| Top 30 on the first half of the data in the top 60 on the second | half | 5 of 24 |
| Rank built on data to an earlier date against the final rank (Spearman) | 0.9 | 0.089 to 0.841 |
| Cited irregular objects in the top 5% | 75% | 4 of the 6 that could be rated |
| Off-routine rows on rocket bodies, debris and logged keepers | about 0 | 0 |
| Top 30 judged irregular in a blind hand audit of their charts | 24 | 27 |

Most of the cause is the data. Five years hold too little history per object: only 33 of the 197
scored departures have three earlier stays to compare with, and only eight objects get any score
from their own stay lengths. They are the same eight that started five or more relocations. Every
other departure is scored by how rarely held objects leave, which ignores timing, so a first
departure after a long hold scores high whatever its timing. The model has faults too: with enough history, it
still misreads about a fifth of the planted trials.

So the rank does not measure broken routine. Below rank 7 its order is set by how many times an
object left and how late. The eight objects that started five or more relocations, with their rank
([`dataset/objects.csv`](../dataset/objects.csv)):

| Object | Owner code | Relocation starts | Years held | Arrivals beside another owner's satellite | Rank |
|---|---|---|---|---|---|
| HYLAS 1 | UK | 13 | 2.75 | 0 | 28 |
| WGS F3 (USA 211) | US | 9 | 3.68 | 0 | 5 |
| SJ-17 | PRC | 8 | 3.99 | 0 | 1 |
| SJ-20 | PRC | 7 | 4.02 | 0 | 3 |
| LUCH (OLYMP) | CIS | 6 | 3.52 | 6 | 2 |
| TJS-3 | PRC | 6 | 3.45 | 0 | 4 |
| JCSAT 16 | JPN | 6 | 4.26 | 0 | 7 |
| LUCH (OLYMP) 2 | CIS | 5 | 2.28 | 2 | 6 |

The method and every check are in
[findings/README.md](../findings/README.md#routine-score-and-irregularity-rank).

