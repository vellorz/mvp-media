# Labelling spec: coordinated body motion in cartoon frame strips

Each strip image is a 5x4 grid of consecutive video frames (30 fps), read left to right, top to bottom. Each tile is labelled with its frame number (e.g. f358). The tiles are a crop around where motion was detected. Characters are flat 2D cartoon figures: big round white head with a drawn face, capsule torso, thin noodle arms with mitten hands, thin tube legs.

For EACH strip, pick the ONE character whose body overlaps the CENTRE of the tile most and who moves (if none is at the centre, the largest moving character; describe them briefly), then for that character fill this JSON object. Look frame by frame; frame numbers must be read from the tile labels. If a part does not change across the strip use type "none" and null frames. If the strip has no character motion at all (only objects/camera), set usable=false.

{
 "id": "<strip id = filename without .jpg>",
 "usable": true,
 "character": "<short description>",
 "head": {"type": "none|snap|inbetween1|graded|nod|tilt|double_take|look_away_back|other", "start_f": int|null, "end_f": int|null,
          "from_angle": "F|L1|L2|L3|R1|R2|R3|profileL|profileR|back|null", "to_angle": "...", "n_drawings": int|null},
   (angles: F = front; 1 = slight, 2 = three-quarter, 3 = strong three-quarter; L/R = the side of the SCREEN the face points to. snap = changes in 1 frame; inbetween1 = exactly one intermediate drawing; graded = 2+ intermediate drawings)
 "expression_change_frames": [int, ...],   (frames where the face drawing/expression changes, any reason)
 "arms": [ {"side": "screenL|screenR", "from_pose": "<word>", "to_pose": "<word>", "start_f": int, "end_f": int,
            "motion": "snap|tween|cycle", "anticipation_f": int, "settle_f": int, "elbow_deg_end": int|null} ],
   (pose words, use these where they fit, else your own short word: rest, akimbo, scratch, chin, point_up, point_out, raise, up, shrug, belly, palm, windup, fling, lift, dip, wave, clap, cross, reach, hold_prop, carry, talk, flail, hands_on_head, cover_face, fist, swing, throw, grab)
   (start_f = first frame the arm differs from its earlier drawing; end_f = first frame of the final held drawing; anticipation_f = frames moving opposite before the main move; settle_f = frames of overshoot before the final held drawing)
 "torso": {"type": "none|lean_fwd|lean_back|lean_side|dip|squash|stretch|turn|bob|other", "start_f": int|null, "end_f": int|null, "deg": int|null},
 "legs": {"type": "none|still|step|weight_shift|bounce|knee_bend|walk|run|jump|kick|sit|stand_up|other", "start_f": int|null, "end_f": int|null},
 "leader": "head|arm|torso|legs|simultaneous|single_part",   (which part changes FIRST; simultaneous = 2+ parts start on the same frame)
 "frozen_parts_while_moving": ["head"|"arms"|"torso"|"legs", ...],  (parts that stay completely unchanged while another part moves)
 "confidence": "high|medium|low",
 "note": "<one short sentence>"
}

Output: write a JSON array of all your strip objects to the output path you were given. Work independently; do not read any other labeller's file. Do not guess frames you cannot see: use null and confidence low.
