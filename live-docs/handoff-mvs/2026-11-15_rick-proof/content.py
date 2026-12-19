V='<span class="tag v">VERIFIED</span>'; I='<span class="tag i">INFERRED</span>'
def tbl(head,rows):
    h=''.join(f'<th>{x}</th>' for x in head); b=''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)
    return f'<div class="tbl"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'
C={}
C['VERDICT']=f'''<p><b>Partly possible.</b> The look can be made on the cloud box. The daily volume of 60-second shorts cannot.</p>
<ul>
<li><b>Works on cloud CPU:</b> real 3D sets and props, soft sun and sky lighting with bounce light, depth of field, bloom, ink outlines, flattened bobblehead heads with swapped faces, and the measured colour grade. Blender 4.2 runs headless here {V}.</li>
<li><b>Render cost:</b> about 42 s per 2K frame on the 4-core box at 8 samples with denoising {V}. 10 s took about 3.8 h. A 60 s short would take about 21 h, so one video per day is not possible on this box.</li>
<li><b>Quality ceiling right now:</b> about 70% of Rick's look by my own estimate {I}. Lighting, depth, outlines and colour are close. The gap is <i>authored detail</i>, not render power: Rick's hero props are sculpted (gold dragons, tufted throne), his textures are hand-painted, and his poses are drawn per beat. This proof's church, piles and props are procedural and simpler.</li>
<li><b>What closes the gap:</b> (1) a GPU. The same scene renders in about 2-4 s per frame in Cycles, or under 1 s in EEVEE, on an RTX-class card {I}. That is your PC through Remote Control, or a rented cloud GPU at roughly $0.50-1.50 per hour (it breaks the $0 budget). (2) A reusable custom prop library, built once in code and then grown: about 1-2 days of modelling time per story world. (3) Shorter videos, 20-30 s, while we stay on CPU.</li>
</ul>'''
C['CHARS']=f'''<h3>Proportions</h3>
<ul><li>The head is about 30-35% of the full figure height, and the head width is about 1.0-1.1 times the torso width. Measured on full-body frames: dragon f168 emperor, buried-man 19.5 s couple {V}.</li>
<li>Arms and legs are single constant-width ink strokes with small oval hands and stub shoes. The torso is a tapered bean with a soft vertical gradient and painted detail: buttons, sashes, armour scales {V}.</li>
<li>Hats sit on the head with the brows tucked under the brim. Heads tilt ±10-15° off the neck on reactions {V}.</li></ul>
<h3>Face changes, frame by frame</h3>
{tbl(['Clip','Frames','What changes','Rate'],[
['Dragon "burst out laughing" (5.6-7.4 s)','f168→f171→f174→f177→f180→f183→f186→f189','Neutral → brows down → eyes become lines → eyes squeezed → blush and closed eyes → open laughing mouth with teeth → head tilts back left → head tilts right','A swap every 3 frames during the reaction '+V],
['Dragon guards, same clip','f180-f222','Each guard swaps on its own timing: drool, ring eyes, then laughing. They are never in sync with the emperor','Off-beat by 3-6 frames '+V],
['Dragon "Then all eight at once" (35.2-36.3 s)','35.20 / 35.46 / 35.73 / 36.00 / 36.13 s','Wide eyes → round eyes and O mouth → frown → squint → hair stands up in shock','5 swaps in 33 frames '+V],
['Buried man (whole video, earlier every-frame log)','all 1,785 frames','Pose to pose: single-frame face swaps, no motion blur on characters, lips move only when the narration quotes speech','Holds of 8-15 frames between reactions '+V],
])}
<p>Laughing is drawn as eyes squeezed into arcs, an open mouth showing teeth and tongue, pink blush ovals, sometimes a tear, and the head rocking back and forth every 3 frames while the torso leans {V}.</p>
<p>The faces never foreshorten when the camera orbits. The outline keeps the same width at every distance {V}. So the faces are drawn 2D art, not modelled 3D faces. Whether the whole character is a flat card or a toon-shaded mesh is {I}: the bodies pick up scene light and colour, such as the light band across the woman's face at 33 s, which suggests lit planes.</p>
<p><b>In our proof:</b> the heads are real 3D flattened spheres with an ink hull and drawn face decals that swap on a schedule (worker: 10 swaps in 63 frames; gondolier: 9 swaps). The bodies are bevelled 3D beans with belts and buttons, and the limbs are ink tubes. The worker's head bobbles on a spring after each mallet hit.</p>'''
C['CAMERA']=f'''<p>Rule seen in both videos: the camera move starts about 0-4 frames <i>before</i> the word, so the named thing is fully on screen when the word lands {V}.</p>
<h3>Dragon (#14)</h3>
{tbl(['Word (time)','Camera / picture','Frames'],[
['"ball" 0.80 s','4-frame zoom punch onto the ball at the dragon mouth','f21-24 (0.70-0.80 s) '+V],
['"emperor" 2.76 s','Crane over the jar lid lands on the emperor and guards','f58-92, emperor framed by about 2.8 s '+V],
['"falls out" 3.92-4.28 s','A dotted ghost ball drops into the frog','f127-133 (4.23-4.43 s) '+V],
['"The whole court" 5.20 s','Fly-over push down the carpet to the emperor','f161-166 (5.37-5.53 s) '+V],
['"a ball dropped" 33.96-34.24 s','The ball leaves the jaw and lands in the frog, and the frog eyes glow','34.00-34.40 s '+V],
['"Then another" 34.76 s','The pull-back begins, and the second ball drops on the word','34.66-35.06 s '+V],
['"biggest army" 14.28-14.76 s','Crane up past the emperor reveals the army painting','13.4-17.8 s '+V],
])}
<h3>Buried man (#10)</h3>
{tbl(['Word (time)','Camera / picture','Frames'],[
['"buried a man alive" 0.24-0.92 s','Push, then crane down into the grave','f8-30 (0.27-1.0 s) '+V],
['"bell" 1.68 s','Travel up the cord to the bell','f56-91 (1.87-3.0 s) '+V],
['"rings faster" 15.76-16.04 s','A slow push accelerates through the window','f487-526 (16.2-17.5 s) '+V],
['"whole street ... porches" 17.2-18.44 s','The dissolve completes at 17.43, then porch lights switch on house by house during the push','17.76-18.43 s '+V],
['"drags the doctor" 21.96 s','Truck with the walkers pinned in frame','f655-720 '+V],
['"his wife isn\'t on her porch" 27.32 s','Accelerating push from the whole house to one dark bay window','f814-879 '+V],
])}
<h3>Our proof</h3>
{tbl(['Word','Camera move'],[
['"Venice built this church" 0.15-1.27 s','Arc and push on the Salute past the striped mooring poles'],
['"on a million" 1.42-2.05 s','Crane straight down through the water line into the cross-section'],
['"tree trunks" 2.05-2.87 s','Pull-back reveals two rows of piles under the church'],
['"hammered" 3.15 s','Close on the pile top: the mallet lands at f97 (3.23 s), the pile sinks 16 cm and the worker\'s face jumps to the impact face'],
['"the mud" 4.39 s','Second hit at f132 (4.40 s) while the camera pulls back to a medium shot'],
['"Centuries later?" 5.15-5.91 s','Head-to-head dissolve to the gondolier, then a pull-back reveals the finished church'],
['"Venice. Now on your wall." 7.83-9.43 s','Dome-to-dome dissolve into the poster, shown whole, then a slow pull-back into the room'],
])}'''
C['TRANS']=f'''{tbl(['','Dragon #14','Buried man #10','Our proof'],[
['Takes','22 (65 s), average 2.95 s','19 (59.5 s), average 3.1 s; 4 one-takes of 5 s or more carry 31 s','4 takes in 10 s (2.5 s average)'],
['Hard cuts','1 (f92/93)','0','0'],
['Dissolves','~18 cross-dissolves of 4-8 frames, each lining up one shape at the same screen spot','17 dissolves of 5-12 frames, 14 of them bridged by an object at the same spot','3 dissolves of 8-10 frames: pile to pile, head to head, dome to poster dome'],
['Camera joins','2 joins made by a camera move inside the throne hall','1 fly-through the window sash','1 continuous crane from air into the cross-section'],
['Motion during dissolves','Both cameras are always moving','Both cameras are always moving','Both cameras moving'],
['Ending','Hard stop 7 frames after the last word, no outro','Hard stop on a held smirk, 16 frames after the last word starts','About 0.5 s hold on the poster after "wall"'],
])}
<p>Source: earlier every-frame logs of both videos plus this pass's 1 fps sheets and dense tiles {V}. Captions sit above the dissolves and never fade. They change 0-6 frames before the word {V}.</p>'''
C['COLOR']=f'''<p>Measured at 2 fps over the whole video: 130 dragon frames and 119 buried-man frames, at 270×480. Medians, with p10-p90 in brackets.</p>
{tbl(['Measure','Dragon #14','Buried man #10','Our week-3 Munich','Our proof'],[
['Saturation mean','0.41 (0.28-0.58)','0.54 (0.37-0.64)','0.38','{{P_SAT}}'],
['Luma mean','0.40','0.39','0.42','{{P_L}}'],
['Black point, luma p5','0.15 (lifted)','0.11','0.09','{{P_P5}}'],
['White point, luma p95','0.79','0.78','0.80','{{P_P95}}'],
['Contrast, luma std','0.18','0.20','0.20','{{P_STD}}'],
['Clipped highlights','0.7%','0.3%','0.4%','{{P_CLIP}}'],
['Crushed blacks','0.2%','0.2%','1.6%','{{P_CRUSH}}'],
['Vignette, corner/centre luma','0.73','0.66','0.68','{{P_VIG}}'],
['Hue share of saturated pixels','red-orange 55%, cyan-blue 29%','red-orange 31%, cyan-blue 43%','red-orange 29%, blue 39%','{{P_HUE}}'],
])}
<p>What reads as "expensive" in the numbers {V}: the blacks are lifted but almost never crushed, and highlights almost never clip, so the image has a soft film-like range. The corners sit about 30% darker than the centre. The palette is a split of warm red-orange key light against cyan-blue fill. Emitters bloom (candles, lamps, lit windows), and backgrounds sit in depth-of-field blur. Our week-3 videos crushed 8 times more pixels to black and had flat, untextured surfaces.</p>'''
C['BUILD']=f'''{tbl(['Shot','True 3D','2D planes','3D / 2D share of the frame'],[
['Dragon throne hall wides (0-13 s)','Columns, throne with tufted cushion, carpets, candles, jar and 8 gold dragons with moving specular glints '+V,'Characters '+V,'about 85 / 15 '+I],
['Dragon macro of the gold head (f25-58)','Sculpted metallic dragon and ball, real bokeh '+V,'None','100 / 0 '+V],
['Dragon balcony army (13.4-17.8 s)','Balcony, urn, statue in the foreground '+V,'The army is one static painting '+V+' and the emperor','about 40 / 60 '+I],
['Dragon jar interior and strata ending','Pendulum, rods, light shafts, cut strata '+V,'None','100 / 0 '+V],
['Buried-man street (17-19 s)','Houses, porches and snow with parallax and perspective in the push '+V,'None visible','about 95 / 5 '+I],
['Buried-man porch couple (19-21 s)','Porch, lanterns, shovel '+V,'Characters '+V,'about 60 / 40 '+I],
['Buried-man certificate (40 s)','Clipboard '+I,'Paper with written text '+V,'about 30 / 70 '+I],
])}
<p>Render method: soft contact shadows, bounce light, bokeh and bloom point to a 3D renderer with global illumination. The ink lines follow 3D edges and silhouettes {V}. <b>Which tool:</b> unknown. YouTube strips the metadata, and the look fits Blender, Cinema 4D, Unity or Unreal equally well {I}. I do not claim Blender.</p>
<p><b>Ours:</b> 100% true 3D. That covers the church (octagon, 16 drum windows, 192-piece ribbed dome, volutes, statues, campaniles), palazzi with window grids, mooring poles, gondola, clouds, the strata section with 64 piles, the 1630s pile field with about 600 piles, the pile-driver tripod, boats, logs, barrels and the room set. The only 2D items are the face decals and the poster image itself.</p>'''
C['AUDIO']=f'''{tbl(['','Dragon #14','Buried man #10','Our proof'],[
['Music genre','Chinese-style melodic tune: pitch classes D, A, G, C, F dominate (pentatonic), F major, about 140 BPM (or 70) '+V+'; plucked or bowed lead '+I,'Darker minor: A minor, about 152/76 BPM '+V,'Original: mandolin tremolo melody, pizzicato bass, accordion pad and glockenspiel at the pivot, D major, 132 BPM, synthesized in code'],
['Music level','22.9 dB under the voice '+V,'22.1 dB under the voice '+V,'21 dB under the voice, constant (no ducking)'],
['Loudness','Voice-active -14.8 dBFS RMS, gaps -30.8 '+V,'-14.0 LUFS integrated, gaps -30.7 '+V,'-14.1 LUFS, true peak -1.5 dBFS'],
['Transition SFX','No separate whooshes found; dissolves are mostly unsounded '+I,'Same '+I,'Soft shimmer whoosh under each dissolve, about 20 dB down'],
['Action SFX','Rubble at 46.7-47.8 s, earthquake at 61.9-63.7 s '+V,'Bell tones at 9.9, 10.9, 27.7-29.3 and 32.1-32.9 s; the bell is the motif '+V,'Mallet thunks on f97 and f132, swoop and bloop into the water, chuckle, wink twinkle'],
['Laughing','Drawn laugh plus a short laugh sound placed in the VO gap: after "laughing" (6.72-7.15 s) and "harder" (23.6-24.1 s) the voice stem stays at -22/-20 dBFS with a noisy spectrum, where the normal gap is -31 '+I+' (measured, not listened to)','No laughs','A short "heh heh" chuckle placed in the gap after "Still standing"'],
['Crowd noise','None: the gap floor equals the music alone '+I,'None '+I,'None'],
])}
<p>Narration: the earlier detector rates it a human recording at 73% {I}. Ours is Drew on eleven_v4 with the Chicago tag style and no speed-up. The SFX were generated custom with ElevenLabs Sound Effects (one take each). The music is original code, with no library or chart audio.</p>'''
C['ASSETS']=f'''<ul>
<li><b>Story props are custom</b> {V}: the 8-dragon seismograph jar, the coffin bell post with its "S. HOLT" plate, the certificate with story text. No pack has these.</li>
<li><b>Set dressing is a consistent house kit</b> {V}: the same bevel softness, line weight and painted texture style on every barrel, house, candle and tree. The buried-man street repeats one porch module with new colours (17.3-18.8 s). Whether that kit was bought and then repainted or modelled by Rick is {I}. Nothing in the frames shows a known pack's signature, and the uniform style means any pack was heavily reworked.</li>
<li><b>Our policy, as built:</b> every object in the proof is generated by <code>build.py</code> and <code>shots.py</code> (Blender Python): primitives with bevels, procedural brick, wave, noise and window-grid textures, and metaball clouds. I used no downloaded models, textures or HDRIs. I rejected pack models because none match Rick's soft-bevel, ink-lined, painted style without a full repaint. Repeated modules (piles, palazzi windows) vary in size, colour and spacing.</li>
</ul>'''

C['PROMPTS']=f'''<p>Text only, not applied. Both prompts keep their data, SEO, trend, Gate 1, Pinterest, Gate 2, archive and limits steps word for word. Only the four blocks below change, and the same blocks go into the Sunday prompt. The volume line depends on a choice the owner has to make (render speed, see the verdict), so I wrote it with the option I recommend and the alternative.</p>
<h3>Replace "VOLUME"</h3>
<pre>VOLUME (owner decision pending): ONE new Blender cartoon short per posting day, 20-30 s
(not 55-70 s) while rendering is CPU-only in the cloud (~40 s per 2K frame = ~6-9 h per short).
If the owner's PC GPU (Remote Control) or a rented GPU becomes the render box, go back to
45-60 s. Never ship a short rendered with fewer than 8 Cycles samples + OIDN.</pre>
<h3>Replace "THE FORMAT" (keep the NARRATOR and audio sentences as they are)</h3>
<pre>THE FORMAT (owner, Nov 15 2026): a TRUE, sourced, surprising story about the poster's place,
built as a real 3D cartoon world in Blender headless (Python scripts only, every model, texture
and character generated in code; no asset packs, no downloaded models/HDRIs). Style = the two
Rick reference videos: bobblehead characters (head width ~ shoulder width, head ~38-45% of body
height), face-decal swaps every 4-12 frames while talking or acting, inverted-hull ink lines,
soft bevels, painted procedural textures, AgX grade matched to the measured reference numbers.
2D only where the references use 2D: painted far skyline cards, cloud cards, documents.
Template = handoff/2026-11-15_rick-proof/ (build.py sets, shots.py cast + cameras, faces.py
expressions, renderall.py, post.py grade/dissolves/captions, synth.py + mix.py audio).
Last 2-3 s: a shape-matched dissolve from a story object onto our real poster on a wall,
poster colour-true and WHOLE (border + bottom text). Captions 1-3 words as before.</pre>
<h3>Replace "REFERENCE-FIRST" (adds the measured targets)</h3>
<pre>REFERENCE-FIRST: Rick's videos #10 and #14 are the SOLE master guide. Before planning, open
the private analysis page (Artifact "Rick-Style Venice Proof") and the teardowns. Every shot names
its reference shot. Targets, checked on the final with /root/rea/tools/color.py (copy in
handoff/2026-11-15_rick-proof/): saturation median 0.40-0.50 (night 0.50-0.55), L p5 0.10-0.20,
L p95 0.74-0.82, clipped highlights < 1%, crushed blacks < 0.5%, vignette ratio 0.62-0.75.
Camera: the move that reveals a named thing starts 0-4 frames before the word. Transitions:
shape-matched dissolves 7-12 frames, both cameras moving, at most 1 hard cut.</pre>
<h3>Replace step 5 (BUILD)</h3>
<pre>5. BUILD each video in Blender (blender 4.2 LTS headless; install script in the proof folder):
(a) Drew VO on eleven_v4 first; whisper word times drive every camera key and face swap.
(b) Sets + cast from the proof scripts; new props are modelled in code per story (hero props get
    the most geometry; repeated modules vary size, colour and spacing).
(c) Workbench preview of every shot (seconds per frame) -> fix framing, grounding, contact,
    eyelines -> ONE 2K Cycles still per shot -> check rules 1-152 + colour targets.
(d) Full 2K render, one Blender process at a time (Cycles CPU, 8 spp, adaptive, OIDN), launched
    with run_in_background, overwrite off + placeholders so a reboot resumes; delete 0-byte
    placeholders before relaunch.
(e) post.py: dissolves, grade, captions; ffmpeg CRF 16 master + <10 MB upload copy.
(f) QA: no black/frozen frames, edge dip scan, -14 LUFS, poster whole, side-by-side page vs the
    matched reference frames, watch the full video in motion. Then Gate 2.</pre>'''

C['RULES']=f'''<p>Proposed rules 142-152 for CHECKLIST.md and project memory. Not added yet.</p><ol start="142">
<li><b>Bobblehead proportions.</b> Head width about equal to shoulder width; head 38-45% of standing height; head bobbles on a spring after every body move (2-4 frame lag, 1 overshoot).</li>
<li><b>Face changes are swaps, not morphs.</b> A talking or acting character changes face decal every 4-12 frames (blinks 2 frames); hold pose-to-pose, no motion blur on characters.</li>
<li><b>Laughs and gag sounds sit in VO gaps</b>, about 20-22 dB under the VO peak, with a matching laugh face on screen. Never under a spoken word.</li>
<li><b>Word-locked camera.</b> The camera move that reveals a named thing starts 0-4 frames before the word; the thing is fully framed when the word lands. Log a word-to-camera table in the Gate 2 note.</li>
<li><b>Measured grade.</b> Every final meets the colour targets (saturation 0.40-0.50 day, L p5 0.10-0.20, p95 0.74-0.82, clip &lt; 1%, crush &lt; 0.5%, vignette 0.62-0.75) and reports them.</li>
<li><b>True 3D first.</b> Characters, hero props and every set object the camera moves around are real 3D. 2D only for far skyline cards, cloud cards and in-world documents, as in the references.</li>
<li><b>Code-built assets only.</b> Every model, texture and character comes from our scripts. No packs, downloaded models, textures or HDRIs.</li>
<li><b>Ink lines are inverted hulls</b>, visible to the camera only (no shadows or bounce light from the hull), constant width, checked on a moving clip for flicker.</li>
<li><b>Culturally matched music.</b> Original bed whose instruments fit the place (mandolin and accordion for Italy, and so on), constant level about 21-23 dB under the VO, no ducking.</li>
<li><b>Poster stays colour-true.</b> The grade never touches the poster's colours; only a light vignette may reach the wall around it.</li>
<li><b>Render budget check.</b> Before Gate 1, multiply frames by measured seconds per frame. If it does not fit the time before posting, shorten the video at Gate 1, never cut samples.</li>
</ol>'''
