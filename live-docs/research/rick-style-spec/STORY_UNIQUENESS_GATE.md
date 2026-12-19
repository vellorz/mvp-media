# STORY_UNIQUENESS_GATE (proposed permanent build-order step 0, before any scripting)
Status: DRAFT for BUILD_ORDER v6 (append-only; not yet merged: the newest BUILD_ORDER_v5, rules file past rule 691 and the master guide are not in the cloud repos, so the merge is done on the PC / next doc-loop pass).
Date: 2026-12-19. Owner ask: confirm a story has not already been told as a short "in a similar way" on YouTube, TikTok, Instagram, Facebook, Pinterest (Rick and competitors); if it has, pick another.

## Test result that shapes the design (evidence, this thread)
- Cloud WebSearch with `site:youtube.com/shorts`, `site:tiktok.com` returned only articles/wikis, no platform results. The cloud cannot do the platform search. [measured, 2 queries]
- So the gate has two tiers. Tier 1 (cloud, cheap) kills obvious repeats early. Tier 2 (PC, real platform search) is the binding check. A story is APPROVED only after Tier 2.

## Step 0.1 Story card (written first, 6 lines)
Protagonist role + goal; the strange act (hook); the doubter; the mechanism/reveal; the payoff object (poster scene); 3 distinct search phrases for the HOOK ACT, not the place name (e.g. "soldiers marched across bridge it collapsed", "man sold the same tower twice").

## Step 0.2 Tier 1 (cloud, any thread)
Search the 3 phrases + "short"/"story"/"history" in plain web search, plus `"<act>" shorts` and `"<act>" tiktok`. Record hits that are a VIDEO about the same act. Any hit that is a cartoon/narrated short with the same act + same reveal = SIMILAR -> drop story now.

## Step 0.3 Tier 2 (PC, binding)
Run on the PC (browser extension / yt-dlp; never ask the owner for commands):
- YouTube: `yt-dlp "ytsearch30:<phrase> shorts" --flat-playlist -J` for each phrase; keep videos <= 90 s or /shorts/. Also search Rick's channel list (RicksClips3000 titles file) by keyword.
- TikTok, Instagram, Facebook, Pinterest: logged-in browser search of the same phrases and the 2-3 hashtags; scroll 2 pages; open any hit whose thumbnail/caption names the act.
- Competitor sweep: titles of the top ~10 history/cartoon-story short channels (maintain COMPETITORS.md), keyword match on the act.
Save one line per candidate hit in STORY_GATE/<story>.md: platform, url, channel, views, length, same act (Y/N), same reveal (Y/N), same visual treatment (Y/N).

## Step 0.4 Verdict (what "similar way" means)
- SIMILAR (reject) = same protagonist-type + same strange act + same reveal/payoff, in a video <= 90 s, on any of the 5 platforms, from anyone. One such hit is enough.
- ADJACENT (allowed, needs a NEW ANGLE written in the story card) = same event told long-form, or in a text/image post, or the act appears only as a side fact.
- Rick has already told it (any similarity) = reject, no angle rescue.
- A long-form YouTube/documentary only = ADJACENT.
- Inability to run Tier 2 (PC off) = story stays CANDIDATE; it can be pre-scripted on paper but no VO until Tier 2 passes.

## Step 0.5 Outputs and gate
STORY_GATE/<story>.md with verdict PASS/REJECT, date, searches run, hits table. Dated before SCRIPT_GATE.md. Probe: file exists, PASS, searches >= 3 phrases x 5 platforms (15 rows, "none found" counts). Fail = pick another story; never loosen "similar".
Also log accepted stories in USED_STORIES.md (title, hook act, date) so the gate also checks OUR OWN back catalogue, and keep REJECTED.md so a rejected story is not re-searched.

## Open items
- Needs owner OK only for: logged-in platform search on the PC browser (read-only, no posting). [INFERRED: default is yes, read-only]
- Pinterest/Facebook search is weak for video; treat "no hit" there as soft, YouTube+TikTok+Instagram as binding. [INFERRED]
