# Arms like Rick's
Measured on seven of his videos: 127 arms (curve side, size) and 70 people cut out at full size (what the two arms do together). Read by eye.

| | Rick | balloon + Beethoven |
|---|---|---|
| elbow | out or down, away from the body; wrong in 3 of 127 arms | on the wrong side in 62 stretches |
| arm length, shoulder-elbow-hand, in head widths | .62-1.07, middle .77 | 1.13 always, so short reaches fold up and elbows stick out |
| two arms visible | 15 mirrored, 18 two different jobs, 9 side by side with both hands on ONE thing, 1 crossed | side by side with hands apart: 51 stretches |
| one arm visible | 21 of 70: the far arm is hidden behind a turned body | |

## Rules
1. Where the elbow goes depends on the hand (armrule.py). Hand low and out to the side: elbow out and up. Hand in front of the body: elbow out and down. Hand above the shoulder: elbow down.
2. Upper arm straight down with the forearm out (mug, microphone) is fine on ONE arm of a front body.
3. Front body: the arms mirror each other or do two different jobs. Never both bowed to the same side.
4. Turned body: one arm, or both hands on one thing.
5. Two people in a shot never stand in the same pose. A crowd of four or more alike is fine.

## Steps
1. Plan: `python3 -I poses.py NAME NAME ...` gives each person a pair of poses. Swap by hand where the story needs a prop.
2. New builds, rig.py: ARM = .31 instead of .45; hanging hand .26 below the shoulder instead of .325.
3. Finished scene, last body step, before light and render: `python3.11 -I armfix.py IN.blend OUT.blend [--rest NAME+1,NAME-1]`. Elbows and lengths only; hands, props and timing stay. `--rest` is only for empty hanging hands.
4. `python3.11 -I armcheck.py OUT.blend` must end in ARMS OK. What armfix cannot repair (TWIN, SAME, SHARE, LONG) needs another pose or a prop nearer the body.

## Tried
All 59 scene files of the two videos: 267 faults, 112 after armfix alone; the largest elbow jump between frames got smaller in the 8 scenes compared. The check finds each arm the owner named: balloon 0:57, Beethoven 0:22, 0:27, 0:31, 0:35, 0:56.

## Not covered
Reads videokit people only (NAME_arm+1, NAME_lean). It does not see grip or things passing through each other (checks thread), nor whether two side-by-side hands hold the same thing: such a TWIN or SAME line may be waived after looking at the frame. The limits come from the same seven videos.
