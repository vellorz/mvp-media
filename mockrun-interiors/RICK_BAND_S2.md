# S2 interiors vs Rick interior band (astra/rick_interiors.json, 116 Rick interior shots from 13 videos)

Advisory band (rule 698): metrics from astra/report.py; '!' = outside Rick p10-p90. Sets are bare (no characters), so plain-wall reads high.

## Before (v2.2, PC 1440x2560 stills + cloud previews)
| still | luma_p10 | luma_p50 | luma_p90 | saturation | delta_b | plain_wall_pct |
|---|---:|---:|---:|---:|---:|---:|
| Rick p10/med/p90 | 14.89/33.84/76.33 | 37.30/93.82/152.14 | 109.40/175.28/226.77 | 0.30/0.48/0.66 | -2.19/11.27/27.74 | 3.31/15.27/31.88 |
| pc_PAY_S25_END_f60.png | 39.52 | 137.65 | 171.45 | 0.42 | 3.17 | 29.79 |
| pc_SHOP_S11_f60.png | 4.77 ! | 50.22 | 135.96 | 0.86 ! | 30.06 ! | 33.66 ! |
| pc_VAULT_S20_B_f60.png | 1.00 ! | 5.28 ! | 55.37 ! | 0.37 | 14.67 | 18.92 |

## After (v3: grade() lift + saturation, cool shadow lift, brighter exposure/bounce, plaster breakup, warmer vault stone; cloud previews 25 %)
| still | luma_p10 | luma_p50 | luma_p90 | saturation | delta_b | plain_wall_pct |
|---|---:|---:|---:|---:|---:|---:|
| Rick p10/med/p90 | 14.89/33.84/76.33 | 37.30/93.82/152.14 | 109.40/175.28/226.77 | 0.30/0.48/0.66 | -2.19/11.27/27.74 | 3.31/15.27/31.88 |
| b_pay_S2_CAM_S25_A.png | 27.91 | 99.35 | 165.66 | 0.62 | -3.04 ! | 32.54 ! |
| b_pay_S2_CAM_S25_END.png | 68.22 | 141.34 | 172.02 | 0.42 | -5.21 ! | 30.79 |
| b_shop_S2_CAM_S10_A.png | 16.25 | 72.75 | 107.10 ! | 0.46 | 13.50 | 26.48 |
| b_shop_S2_CAM_S11.png | 52.46 | 90.27 | 185.61 | 0.45 | 7.73 | 24.42 |
| b_shop_S2_CAM_S21.png | 48.58 | 111.01 | 140.78 | 0.38 | 6.37 | 30.91 |
| b_shop_S2_CAM_WIDE.png | 24.82 | 77.88 | 122.50 | 0.48 | 9.60 | 18.86 |
| b_shop_S2_CAM_WINDOW.png | 29.74 | 80.29 | 154.90 | 0.36 | 1.04 | 23.92 |
| b_vault_S2_CAM_S20_A.png | 19.13 | 61.52 | 159.56 | 0.30 | 2.46 | 19.61 |
| b_vault_S2_CAM_S20_B.png | 22.19 | 50.32 | 82.76 ! | 0.55 | 30.36 ! | 6.06 |

Before: SHOP crushed blacks (p10 1-7 vs Rick >= 15) and oversaturated (0.72-0.88 vs <= 0.66); VAULT p50 5. Cells inside the band: before 11/18 (PC stills), after 48/54 (cloud previews of 9 stations). Remaining: PAY lit-minus-shadow b* negative (the poster's blue sky/water are the brightest pixels; fixed artwork), vault S20_B small bright lantern pool.
