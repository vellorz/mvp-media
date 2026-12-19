# G113 Catalog label audit (ALL.tsv), Dec 7 2026 14:13Z
Each row was checked against the 2 fps sheets (/root/g61/cat/<vid>/sheet_NN.jpg, local) for #14 32-48 s and #24 16-32 s. n = 29 rows.

| video | rows | class right | time right (+-0.5 s), when the class is right |
|---|---|---|---|
| #14 32-48 s | 16 | 11 (69 %) | 11/11 |
| #24 16-32 s | 13 | 12 (92 %) | 12/12 (lawn-chair sit lands at 19.5, not 19.0) |
| **total** | 29 | **23 (79 %)** | 23/23 |

## Wrong rows
- **#14 32.0 'sit':** the inventor stands at the campfire.
- **#14 33.0 'lean (talk/listen)':** he is asleep against the jar (Zs). The pose is right but the class is wrong.
- **#14 34.0 'stand-up':** no stand-up; he sleeps, and the ball drops (G112 B2).
- **#14 34.5 and 35.0 'body-turn':** no turn; this is an eye-open face beat.
- **#24 29.0 'stand-up':** he has already climbed out, so this is a furious held pose (G112 B6 was also not a stand-up).

## Reading
- The catalog was labelled at 2 fps from verbs in the captions. Its errors cluster in quiet scenes (sleeping, idle), where a caption verb or a face beat got labelled as a body action. Stand-up and body-turn are the least reliable classes. Action-heavy scenes (#24 vehicles, chop) are ~92 % right.
- **Use rule:** treat ALL.tsv as ~80 % reliable. Before using a row as a test or trace case, confirm it on a 30 fps burst (burst.py). This is especially important for stand-up, body-turn and lean rows.
