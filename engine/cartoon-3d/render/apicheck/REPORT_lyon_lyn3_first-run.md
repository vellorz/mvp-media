# apicheck report (24 frames, claude-opus-5-5)
Spend this run: $0.196 (log: /home/user/mvp-media/engine/cartoon-3d/render/apicheck/SPEND_LOG.jsonl)

| rule | verdict | fail frames | evidence |
|---|---|---|---|
| R473 | FAIL | 17/17 | t0022.32.jpg: The standing character's long thin legs bow outward in a parenthesis shape rather than running as straight parallel tubes.; t0024.94.jpg: The character's legs splay outward in an inverted-V / diamond stance while standing, rather than straight parallel tubes.; t0019.69.jpg: Left character in brown coat stands with legs bowed outward in a parenthesis shape. |
| R476 | FAIL | 16/20 | t0022.32.jpg: This street shot shows only one person and no handled prop.; t0024.94.jpg: This street shot shows only one character, with no crowd and no handled prop.; t0045.95.jpg: Wide street establishing shot shows zero people and no handled prop. |
| R477 | FAIL | 7/18 | t0022.32.jpg: The character is extremely tall and thin relative to the ground-floor doors, and storey heights do not match the human-scale ratios.; t0024.94.jpg: The character is roughly as tall as the ground-floor door openings, and the cobbled street is a large empty span.; t0045.95.jpg: Street opens onto a huge empty flooded expanse far wider than 6 character heights. |
| R479 | FAIL | 11/17 | t0022.32.jpg: A white rim band hugs the outside of the character's black outline.; t0024.94.jpg: A white rim hugs the outside of the character's ink outline, most visibly along the legs and feet.; t0048.58.jpg: A pale cream rim hugs the outside of the character's ink outline, clearly lighter than the dark background. |
| CONTRAST | FAIL | 6/24 | t0045.95.jpg: No 2D characters present to contrast with the lit 3D street environment.; t0032.82.jpg: No characters are present, and the world has warped, blown-out procedural cobbles with a washed-out white sky that reads as low quality.; t0040.70.jpg: The world is a simple blocky low-detail set with no characters, so it reads as a placeholder. |
| L09 | FAIL | 3/17 | t0022.32.jpg: The vest and trousers are flat colour fills with no fabric texture.; t0024.94.jpg: The blue coat and yellow scarf are flat colour fills with no fabric texture.; t0017.07.jpg: The red vest and top hat are plain flat colour fills with no fabric texture. |
| L11 | FAIL | 17/17 | t0022.32.jpg: There is no coloured directional rim light on the character, only a white outline.; t0024.94.jpg: No coloured directional rim light is visible on the character.; t0019.69.jpg: No coloured directional rim light is visible on the characters in this sunlit scene. |
| L13 | FAIL | 10/16 | t0022.32.jpg: No clear directional ground shadow from the character is visible on the cobblestones.; t0024.94.jpg: The character casts no clear directional ground shadow on the cobbles.; t0014.44.jpg: Shadows from the wall are visible, but no clear directional ground shadow is cast by the character's own figure. |
| L14 | PASS | 0/1 |  |
| L16 | FAIL | 11/24 | t0024.94.jpg: The frame is uniformly sharp with no visible depth-of-field blur.; t0019.69.jpg: The whole frame is uniformly sharp with no depth-of-field blur.; t0032.82.jpg: The frame is uniformly sharp, with no foreground or background depth blur. |
| L17 | PASS | 0/2 |  |
| L18 | NA | 0/0 |  |
| L20 | PASS | 0/2 |  |
| L28 | FAIL | 17/17 | t0022.32.jpg: The standing legs are bowed outward and the arms hang as stiff straight sticks.; t0024.94.jpg: The standing legs are splayed rigid sticks rather than straight parallel legs.; t0019.69.jpg: Arms are curved, but standing legs on the left and front characters are bowed. |

OVERALL (blocking rules): FAIL
