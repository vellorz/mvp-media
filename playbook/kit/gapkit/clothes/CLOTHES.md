# Clothes like Rick (Dec 23)
17 people in Rick's videos 22, 24, 34, 35, looked at close up by one reader, against our 19 outfit cards for balloon and Beethoven.

| | Rick | Ours |
|---|---|---|
| One repeated pattern over the whole body | 3 of 17 (scale armour, studs, quilting) | 13 of 19, mostly dots |
| Kinds of sewing on one person | 4 (3 to 6) | often only a belt or straps |

## Rules
1. **One calm colour** for the garment, a second for collar, belt or trim, metal for buttons and buckle. No dots. A pattern only where the garment really has one (armour, quilt, tartan), at most 1 person in 4.
2. **At least 4 kinds of sewing that tell the job:** collar, button row, pockets with flap and button, belt with buckle, pouches, strap, seam with stitches, apron, medal, patch, piping.
3. **They sit on a round body:** in a side view the button row moves to the edge and the pocket turns with it. All six views are drawn from the same outfit.
4. **Light:** a soft bright strip down one side, darker on the other side and below.
5. **Change the outline** for robes, coats and skirts: a hem that flares below the body (Rick's armies in video 22).
6. **Hats** get the same care: brim, band, badge, two seam lines, one highlight.
7. Two people of one group share the uniform and differ in one thing (patch, medal, bent collar, missing button). INFERRED.

## Tools and check
- `tailor.py`: an outfit in 5 to 10 lines, drawn for all six views on the body shape of an existing card. Use the card of the same person as the blank, or the width changes.
- `redress.py IN.blend OUT.blend CARDS OLD=NEW`: changes clothes in a finished scene file, motion untouched. Tested on Beethoven scene p14a.
- `outfitcheck.py FOLDER`: all cards of the cast; fails one-pattern casts, outfits with fewer than 7 drawn pieces, missing views and clothes that turn the other way than head and shoes (`test_clothes.py` proves it). The 7 is our own limit: Rick's cards can't be measured alone.

## Limits
Hats and swinging skirts have their own tools, see the last section.

## Hats and skirts (added Dec 23)
- **Hats: `hatter.py`**, 11 kinds (nightcap, flat cap, peaked cap, helmet, tin helmet, tricorn, wide brim, chef, bandana, bonnet, straw), drawn with light from one side, seams, a trim and one badge. Change colour, trim and badge for every person; `actor.hat(name, w)` puts it on; widths tried on a head of normal size: peaked .36, nightcap .38, tricorn .48, wide brim .52. The old kit hats (cap, nightcaps, matelot) are flat one-colour shapes: don't use them in a new film. A hat reaches down to the brows, is at least as wide as the head, sits a little askew.
- **Long skirts: `skirt.py`** on a finished scene: `python3.11 -I skirt.py IN.blend OUT.blend WHO=R,G,B[:knee|lap]`. Rick's widow and neighbour are a bean on a plain cone, as tall as the bean, two or three straight folds, one side darker. Legs are never seen, the walk is told by the hem that lags and swings back. Knee length keeps the legs. Sitting seen from the side or three-quarter: `lap` (flat over the thighs, fold at the knee, straight down, feet stay; tried on one sitting person). Sitting seen from the front isn't solved: `long` hangs behind the stool, so turn her or put a table in front.
- Women in stories before 1920 wear the long one. A row of stick legs under every woman was one of our tells.


## Work apron and cloth grain (added Dec 23, owner: "the apron is badly designed and needs much more detail", clothes need visible grain)
- `Outfit.workapron(col, bind, stripes=, tools=(..), stain=, patch=)`: straps, bib with a dark binding, stitched sides, waist tie with a bow behind, two pockets with a tool sticking out, stain, folds, hem. Modelled on Rick's two clear aprons (17 f1320 smith, 04 f330 chef). The plain `apron()` is only for people far away. Other cloth, binding and tools for each trade, and the apron is **used** in the scene: a tool comes out, hands get wiped.
- `Outfit.cloth('linen' | 'canvas' | 'wool' | 'twill' | 'leather' | 'knit')`: last line of every outfit, so no garment is one smooth colour. Rick shows weave only now and then; on every garment is the owner's wish.
- A napkin tied round the neck is not an apron: no blank white shape on a body.
- Repaired: areas that run round the body no longer get cut off in a straight line in the three-quarter views.
