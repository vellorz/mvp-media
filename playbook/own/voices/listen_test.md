# Listening test: hear a character voice before the owner does (Dec 23)
Measurements cannot tell "evil monk in a cave" from "kind monk at a door". A model that hears audio can.
1. Put the line in the finished scene (picture + narrator + music + effects). Also make a voice-only clip on a grey card.
2. ElevenLabs flow: creative_attach_reference_file (mp4 by URL) -> llm node, model gemini-4-neon-llm, clip on reference_video. About 20 credits a listen.
   gemini-3.1-pro is not reliable for this: on a long reel it invented voices. Judge ONE clip per question; answers late in a reel contradicted earlier ones.
3. Ask: who would you guess is speaking without the picture, age, accent, mood, where is he, any echo; dark, evil, frail, echoing, robotic, too much like the narrator or out of place; score 1-10 for face, gesture and place.
4. Always include the rejected voice (trap) and the narrator speaking the line (control). The listener must fail the trap, or its answers don't count.
   Dec 23: rejected abbot 1/10 "villain in a stone cavern"; narrator himself 5/10 "too much like the narrator".
5. Pass = every fault answered "no" for monk and shop man, 8 or more, on two separate listens, and the blind clip guesses the right kind of person.
Casting: start from the scene (weather, face, gesture, mood), dry and close, no added echo, narrator's pace and level. Rick's 13 quoted lines sit within -0.9 to +1.6 dB of his narration and mostly at a higher pitch.

## Added Dec 23, after the balloon and Beethoven round
- Never put clips on a public branch. Push to a private one (mvp-bridge), take each file's download_url from `gh api .../contents/...` and attach it at once: the link dies after a few minutes. Then remove the clips.
- Leave 0.5 s after the line in the clip, or the listener reports it as cut off.
- What failed: whispering or trembling ("horror"), gravel and shouting low ("brute"), deadpan ("flat"), an American accent close to the narrator ("he just raised his voice"). What passed: bright, punchy, one clear stereotype.
- Second question: "You rejected a voice last week because it sounded like an evil man in a cave. Anything weird, cut off, dark, echoing or mismatched? Accept, yes or no? Score, worst thing."
- One take can hold two different-sounding lines: test every line, not every character.
- A short line can pass two listens by luck (9, 9, then 5). For the final pick, fix the bar first, then take three strict listens. If it is called deep or boomy, compare 120-300 Hz against 400-1250 Hz with an accepted line of the same voice and lower the excess with a low shelf.
