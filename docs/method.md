# Method

## Scope

It reads every published two-line element set (TLE) from 2021 to 2025 for the 1,804 objects in the
GEO region and writes one row for each change. The five objects held out for scoring are left out,
so the list covers 1,799 objects.

A `keeping_stop` row is only the end of station keeping; a later move or climb is its own row.

## Steps

1. **Collect.** From yearly full-catalogue TLE bundles, keep every object with any element set in
   ESA's GEO region (mean motion 0.9-1.1 rev/day, eccentricity at most 0.2, inclination at most 70°).
2. **Clean.** Drop alternate orbit solutions: runs of up to 10 days whose semi-major axis or
   inclination jumps away and comes back while the mean longitude carries on, and lone sets 10 km
   or more off their neighbours.
3. **Label the mode.** Classify each 30-day window with ESA's classes: held in longitude (with or
   without inclination control), drifting, librating around 75° E, 105° W or both, or inclined.
4. **Find burns.** A step detector looks for steps in the mean semi-major axis against the local
   scatter. Its thresholds were chosen on ISS reboosts and checked on QZSS operator logs.
5. **Date each change.** Where the mode changes, find the day. A departure is the first element
   set that leaves the held drift band or longitude box and stays out for 5 days; the end of
   keeping is the last burn plus half the usual interval between burns.

Every rule, threshold and source is in [orbit_watch/README.md](../orbit_watch/README.md).

