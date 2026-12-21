# Track B: 25-shot assembly plan (05:50Z Dec 21)
Source: lead shotplan rnzi6r@06180304 mockrun-2026-12-19/lead/plan/shotplan.json. One .blend per journey (shared camera rig per K),
built by mt_build.py generalised per journey, then mt_chain.sh @48f12ffa, then the 12 B gates + seamcheck, then a job in mockrun-r-queue.

| Journey | Shots | Frames | Set | Cast | Notes |
|---|---|---|---|---|---|
| J1 | S01-S05 | 0-467 | S gate (occupu@85a4dc9b) | soldiers x2 (713 copies), monk | S03 wince vox; S05 already in motion test |
| J2 | S06-S09 | 467-749 | S street shop | monk, shop man, extras x2 | S06-S08 = motion test v3e; add S09 point/pan |
| J3 | S10-S11 | 749-931 | S2 bakery interior | monk | oven dive |
| J4 | S12, S14, S16-S18 (+inserts S13, S15 = J4i) | 931-1357 | S street | monk, shop man, boy, family x5, crowd x10 | S16 "ooh", S18 gulp vox |
| J5 | S19-S20 | 1357-1509 | S2 SHOP_S19 interior | shop man, bakers x3 | new oven doors swing (attachcheck) |
| J6 | S21 | 1509-1585 | ? (lead) | monk | turn beat |
| J7 | S22-S24 | 1585-1876 | modern queue + private door + tins | crowd x12, bakers, customer | dissolve in |
| J8 | S25 | 1876-1975 | bakery wall | monk, shop man | full poster + border >= last 30 f |

Order: J2 (closest to v3e) -> J1 -> J4 -> J3/J5 interiors -> J7 -> J6/J8. Each journey: stills first, gates, then queue.
- S @7660031 (07:45Z): street sugar table at y 1.9, MARK_table (-5.0, 1.9, 0.875), one assembly; drain grate at (-5.3,-0.5) on the road: keep feet off it. Re-read MARK_table when placing characters at the table.
