# Handoff: overview of the Modern Vista Prints marketing harness
Written 2026-10-28 by Claude (Head of Social Media), from project memory, this workspace, the vellorz/mvp-media repo and the live Sunday routine. Items I could not check today are marked [unverified].

## What it is
A mostly hands-off system that turns the shop's own vintage travel posters into weekly social posts, schedules them on five platforms for $0, measures them, and feeds what it learns back to the owner's Hermes agents, which handle Etsy listing SEO.
- Shop: Modern Vista Prints (Etsy), 600+ listings, vintage travel posters only.
- Goal: from ~4-5 sales a month (Oct 2026) to 100+ a month and ~10k followers on the lead platform by about Apr 2027. Etsy orders are the number that counts.
- Budget $0. Organic only: no ads, discounts, coupon codes, seller hashtags or follow-backs.

## Who does what
| Agent | Runs where | Job |
|---|---|---|
| Owner (Artemiy) | - | Approves scripts (Gate 1) and finished posts (Gate 2). Makes Etsy listings in mydesigns.io. |
| Claude (Marketing) | Claude cloud, project "Etsy Social Media Marketing" | All social: research, scripts, videos, carousels, pins, scheduling, analytics, weekly handoff. Never touches Etsy listings. |
| Hermes (Chief of staff) | Owner's desktop PC (Tailscale `desktop-j4s6hto`, Ollama) | Coordinates the agents on the Hermes Kanban board; proposes up to 2 experiments a week and the weekly targets. |
| Research agent (local Qwen) | Owner's desktop PC | Keyword and buyer research, Etsy listing SEO edits. |
| Mission Control dashboard | Owner's desktop PC [unverified: exact location of its code] | Owner's dashboard (Today, Research, Content, SEO lab, Approvals screens). Publishes insight files to the shared brain every hour while the PC is on. |

## The weekly loop
Scheduled task "Weekly social plan" (`trig_01VkpfBg45X4spiEHUTVnMmh`): Sundays 12:00 Central, cloud, PC can be off. Posting weeks run Mon to Sun. Next run: Sun Nov 1 (for Nov 2-8).

**Part A, Sunday (automatic):**
1. Read the shared brain first (FORMATS.md, lessons.md, research/, insights/, approved experiments/).
2. Data sweep: Buffer metrics (IG, FB, TikTok videos), Metricool (TikTok, YouTube), `social-daily.md` for per-day views.
3. SEO and competitor research, including the claude-seo method (see `2026-10-28_claude-seo-addendum.md`).
4. Gate 1: one Claude Doc "Week NN scripts" with numbered items, posted in the thread. Write the Gate 1 approval file and handoff to the repo. Write `pinterest-status.md` = "waiting for the owner's PC". STOP. Nothing is built.

**Part B, when the owner says "finish this week":**
5. Apply script changes, mark Gate 1 approved (with items/changed counts).
6. Remote Control on the owner's laptop reads Pinterest Analytics in Chrome (read only). If that fails: "not recorded", never estimated.
7. Build videos, carousels and pins; archive the week; push media to the repo; copy to the owner's Desktop.
8. Gate 2: final look. After the owner's OK, schedule everything and record post IDs.
9. Write the handoff again, and add lessons to `hermes/lessons.md`.

If approval comes too late for Monday's slot, that post moves to the next good slot rather than being rushed.

## Scheduling stack (all free)
| Tool | Platforms | Limits and notes |
|---|---|---|
| Buffer Free (org `6ac18a27c8c42066b0547a6b`) | Instagram `6ac1c7586a5c39ccb60aaa20`, Facebook `6ac1ca6d6a5c39ccb60abb45`, TikTok videos `6adab7b1778b240e2f9627fe` | No monthly cap; 10 queued per channel, so refill mid-week if needed. Always set the video title (FB Reel titles can't be added after publishing). FB gets its own posts (IG auto-share doesn't fire for scheduled posts). |
| Metricool Free (brand `7225318`, label "nicovarensart" is stale) | YouTube Shorts, TikTok carousels (autoAddMusic) | 20 published per network per month, resets on the 1st. |
| Pinterest native scheduler | Pinterest | Claude operates it in Chrome on the owner's laptop via Remote Control. Needs the laptop on, and the owner's OK before clicking Schedule. |
| GitHub repo vellorz/mvp-media (public) | - | Hosts media as public URLs for the schedulers, plus the shared brain. |

TikTok is a personal account (no Business/Creator). No Twitter/X.

## Content engines (all built in code, $0)
| Engine | Location (under modern-vista-social/) | Use |
|---|---|---|
| Collage engine v2 "ticket collage" | `brand/collage-engine/engine-v2/` (README, examples) | Current video engine (Remotion 4.0.537). One cfg file per post sets palette, fonts, scenes and items, so every post looks different. |
| Voiceover | `engine-v2/vo_pipe.py` | ElevenLabs "Archer" voice, aged a tad, for the mascot Mr. Hale (optional, waist-up only, lip-synced). |
| Music | `engine-v2/synth2.py`, mixer `mix2.py` | Original music composed in code (owner's taste: melodic house / UK garage). Music bed at one steady level, no ducking; mixer prints a check (VO gaps vs under VO < 2 dB). |
| Carousels and pins | `engine-v2/carousel-pins-make.cjs` | TikTok 9x16 + IG 4x5 carousels (never slideshows) and Pinterest pins. |
| Older engines | `brand/collage-engine/` (v1, carousel, zermatt-wip), `brand/music-engine/synth.py`, `brand/mascots/mr-hale/` | Reference only. |
| Etsy listing video | `etsy/listing-video/` | One shop-wide 10 s silent 1080x1080 loop for every listing (sunlit wall, 7 posters swap, torn-paper end card). Approved Oct 28. Uploading to listings is manual in Shop Manager. |

Current video rules (from week-1 data): 13-16 s, hook on screen at 0 s, end question on screen, weekly TikTok vote carousel. Images: own posters, code-drawn shapes, public-domain/CC0 archives only (pngimg.com is out: CC BY-NC).

## Shared brain (repo vellorz/mvp-media, folder hermes/)
Hermes syncs it every hour. Format rules are in `hermes/FORMATS.md`.
| File | Written by | What |
|---|---|---|
| `handoff/latest.md` (+ dated copies) | Claude | Weekly plan, post IDs, takeaways, tried -> result. Under 400 words. |
| `approvals/YYYY-MM-DD_week-NN_gate-N.md` | Claude | Gate status (waiting/approved, items, changed). The dashboard tracks how close the team is to posting without approvals. |
| `lessons.md` | Everyone | What works, with real numbers and confidence. Read before planning. |
| `research/` | Research agent | Findings, assigned Saturday for the Sunday run. |
| `insights/posting-times.md` | Mission Control (hourly) | Best slots per platform, strong/weak ratings. Used to pick post times. |
| `insights/social-daily.md` | Mission Control (hourly) | Views per platform per day. "not recorded" = missing, never 0. |
| `insights/seo-scoreboard.md` | Mission Control (hourly) | Which listing SEO edits beat untouched listings (today: better 1, same 18, measuring 131). |
| `experiments/`, `targets/` | Hermes | Experiment proposals and weekly targets for the owner's Approvals inbox (empty so far). |

## Where things live
- Workspace: `/mnt/project-files/modern-vista-social/` (CLAUDE.md is the map; brief, strategy, research, brand-kit, asset-index, weekly, brand, etsy).
- Weekly archive: `weekly/YYYY-MM-DD_week-NN/` in the workspace, mirrored in the repo `weekly/`, and copied to the owner's Desktop folder "MVP - Weekly Marketing".
- Owner's PC folders (read-only): poster upscales, logos, style references, and `ModernVistaPrints-Claude-Handoff`.
- Handoffs: this folder (`handoff/`), plus `hermes-handoff.md` (updated each Sunday).

## Status today (Oct 28)
- Week 01 (Oct 23-29): scheduled and running (18 posts + 8 pins).
- Bridge (Fri Oct 30 to Sun Nov 1): approved and scheduled Oct 27, 2 videos, Vote No. 02 carousel, 2 pins. IDs in `weekly/2026-10-30_bridge/schedule.md`.
- Week-1 results (low confidence): ~4 s average watch on every platform; TikTok vote carousel best at 7% ER; IG/FB carousels near-zero reach; no link clicks yet.

## Known gaps and risks
- The Sunday task keeps its old saved session, which may still have the old blocked network. Each run checks access first; if sites are still blocked, recreate the task with the same prompt.
- The claude-seo addendum and the Etsy listing video source sit on repo branch `claude/project-thread-1je1p3`, not on `main` yet, so Hermes doesn't see the addendum.
- Mission Control files only update while the owner's PC is on. Per-day view data starts Oct 27.
- Pinterest and the Desktop copy need the owner's laptop on with Chrome signed in.
- Etsy pages: Etsy showed "Access is temporarily restricted" after ~150 page reads in the owner's Chrome; go easy.
- Metricool's 20-per-month cap limits YouTube and TikTok carousels.
- Mission Control's code, screens and refresh logic are described here only from FORMATS.md and the routine prompt [unverified].
