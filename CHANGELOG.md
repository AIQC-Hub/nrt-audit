# Changelog

## 1.1.0 (2026-12-06)

Bundles ctddump 0.43.1 and nrtqc-diff 0.25.0, with seastamp 0.19.1 and
nrtqclib 0.1.7 as before.

- ctddump 0.43.1 reads each file in its stored order before the merge
  (`markpres`, in place of `checkpres`) and keeps the upcast of a full
  down-and-up cast as a profile of its own. `markpass` marks every profile as
  a downcast, an upcast or merged passes, and drops none for its passes. The
  cleaning runs `dropqc`, `filter`, `markpass` and `dropna`, then `markdup`
  and `dedup`.
- ctddump 0.43.1 drops only the obvious duplicates (copies within one file,
  profiles sharing a date and position) and links the others. It marks the
  levels that repeat a pressure, drops none, and sets Sea-Bird's bad value
  (-9.99e-29) missing in temperature and salinity.
- nrtqc-diff 0.20.0 to 0.25.0 set the merged passes and upcasts apart in
  groups of their own, add the dashboard's Values page, compare each linked
  group once, and give each profile a class per side, with the Analyses
  pages Merged passes and upcasts and Why the flags differ.
- The ctddump and nrtqc-diff pages, the Example's step 2 and the Overview
  follow these versions.

## 1.0.0 (2026-11-27)

The first release, bundling ctddump 0.37.2, seastamp 0.19.1, nrtqclib 0.1.7
and nrtqc-diff 0.18.0.
