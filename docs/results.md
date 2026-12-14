# Results

| Check | Result |
|---|---|
| Real GEO events from cited public sources, dev split | 13 of 13 found, median date error 2 days |
| The same, held-out test split | 18 of 20 found, median date error 5.5 days |
| 500 relocations planted in held satellites' element sets | at 0.1-3°/day, both ends found in 148 of 150 (dev) and 147 of 150 (test), median date error 0 days; at 0.02-0.1°/day, 89 of 100 and 91 of 100 |
| False events on satellites with published burn logs while on station | 0 in 6.46 object-years (QZS-3, QZS-6, Fengyun-2H) and 0 in 2.15 object-years on the held-out Fengyun-2F and Fengyun-4A |
| 50 events drawn from a frozen copy of the list, judged by hand from the element sets | 47 real with the right type; of the 45 that could be dated, median error 0 days, 42 within 3 days |
| Dated claims from operators and the press, searched for after the list was final (50 objects, 179 searches) | all 9 match, on 7 objects, median date error 1 day, worst 5; no dated claim was found for 38 of the 50 objects |
| ISS burns in 2024-2025, held out from tuning the step detector | all 35 covered NASA and Roscosmos burns found; 35 of 42 detections match a listed burn |

Nine of nine is a small base: the one-sided 95% lower bound on agreement is about 0.72. Analyses
built on the same public element sets are counted apart, and 20 of their 26 claims match.

![Relocations and graveyard moves in the GEO belt, 2021-2025](belt_relocations.png)

Each line is one relocation from the list, from its start date and longitude to its end; crosses
mark graveyard moves. Redraw it with `python tools/relocation_chart.py`.

How each number was measured, with the full breakdowns and caveats:
[findings/README.md](../findings/README.md), which also lists the leads from the ISS work.

