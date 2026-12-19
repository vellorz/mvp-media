# Labelling instructions: action windows (definitions v5, Track 2)

You label 100 short windows of animation. Work alone. Do not look at any other labeller's output, any earlier timing log, or any tool output. Use only the two images in each pack.

## What you get per window
Folder `packs/wNNN/` (NNN = 000 to 099):
- `sheet_full.png`: all 36 consecutive frames of the window as full frames, 6 x 6 cells, read left to right, then top to bottom.
- `sheet_crop.png`: the same 36 frames, zoomed in on the area that changes most. Use it to see small changes such as eyes, mouth or hands. The area is chosen automatically and may miss some actions, so always check the full sheet too.

Each cell has a black band above it. The big yellow number (00 to 35) is the window-relative frame number, and that is the only number you use. The small blue `fNNNN` is the absolute frame number. Ignore it in your answers.

The video plays at 30 frames per second, so 36 frames last 1.2 s. Captions and other text on screen are not character actions. Do not label them, and do not label pure camera moves, cuts or dissolves. You may mention these in `notes`.

## Action types (use exactly these words)
`snap`, `tween`, `redraw`, `cycle`, `walk`, `turn`, `sit`, `stand`, `throw`, `fall`, `impact`, `gesture`, `face change`, `mouth change`, `none`

- snap: a pose jumps to a new pose with no in-between frames (0 or 1 frame of transition).
- tween: a smooth in-between move from one pose to another that is not covered by a more specific type below.
- redraw: the same pose is redrawn, so the lines boil or jitter without a pose change.
- cycle: a repeating loop such as a wave, a bob or blinking in a loop, but not walking.
- walk: walking or running steps.
- turn: a body or head turn to a new facing.
- sit, stand: sitting down or standing up.
- throw: throwing or tossing an object.
- fall: a character or object falls.
- impact: a hit or landing, often with a squash or a shake.
- gesture: an arm, hand or head gesture such as pointing, a shrug or a nod.
- face change: the eyes, brows or whole expression change. Count a blink here.
- mouth change: only the mouth changes shape (speech or a mouth pose).
- none: the window has no character or object action. Use it only as the single entry for that window.

If one movement fits two types, choose the more specific one (for example walk rather than tween). When different characters or different body parts move, list each one as its own action.

## Timing rules (window-relative frames, 0 to 35)
- start = the first frame that differs from the held pose before it.
- end = the first frame of the new hold, meaning the first frame after which the pose stops changing.
- If an action is already running at frame 00, use start = 0 and say so in `notes`. If it is still running at frame 35, use end = 35 and say so in `notes`.
- For a snap, end is usually start (the new pose appears in a single frame).
- overshoot = `yes` if the motion goes past its final pose and then settles back (for example a head that tips too far and returns). Otherwise `no`.
- confidence = a number from 0 to 1 for how sure you are of the type and timing.

## List every action
List every action you can see in the window, including small ones such as blinks, mouth changes, a small hand move or a background character moving. Do not merge two separate actions into one entry. If nothing moves except the camera, captions or the lines boiling, write one `none` entry (or a `redraw` entry if the lines are redrawn).

## Output: one JSON object per window
```json
{
  "window_id": "w000",
  "actions": [
    {"type": "face change", "start": 7, "end": 9, "overshoot": "no", "confidence": 0.8},
    {"type": "gesture", "start": 12, "end": 20, "overshoot": "yes", "confidence": 0.6}
  ],
  "notes": "left character blinks; right character raises arm; caption changes at 16 (ignored)"
}
```
For a window with no action, use `"actions": [{"type": "none", "start": null, "end": null, "overshoot": "no", "confidence": 0.9}]`.

Hand in all 100 objects as one JSON array, ordered by window_id. Use only the type words above, integers from 0 to 35 for start and end, and `"yes"` or `"no"` for overshoot.
