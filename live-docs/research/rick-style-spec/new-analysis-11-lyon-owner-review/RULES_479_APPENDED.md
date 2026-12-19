# Rule 479 (OWNER-TASTE, Dec 3 2026 22:14Z) - overrides rule 433 / Antigravity recipe 1.2
Owner, verbatim: "And get rid of the white outline on characters from now on. I dont like that look."
479. No white/pale/cream outline, sticker rim or halo around characters in any future render. Remove the pale sticker-rim compositor pass (433: matte dilate -> minus matte -> screen #f5f0e8) and any cream wrap/light rim drawn as a pale band outside the ink. The black ink contour stays. Check: on character edges, the 3 px band outside the ink must not be lighter than the adjacent background by > 8 % luma (blocking).

# Rule 480 (OWNER-TASTE, Dec 3 2026 22:25Z) - downloaded 3D assets and props
Owner, verbatim: "You are able to download assets too but only if they match the degree of high quality nature we try. Holding such props and assets, or actions associated with them, but look at least semi realistic."
480. Builders may download 3D models, props, textures and HDRIs (CC0 first: Poly Haven, ambientCG, Kenney, Quaternius; or free models whose licence allows commercial use). Use one only if it matches our high-quality look. Props, the way characters hold them, and the actions done with them must look at least semi-realistic (real grip, real weight, the tool used the way it works; rules 374/441). Log source URL + licence per asset in the build folder's ASSETS_LICENSES.md.

# Guiding principle (OWNER, Dec 3 2026 22:26Z) - governs 478-480
Owner, verbatim: "What makes the scenes interesting is that the 2D nature of the charcters with their rather simple design live in a high quality world, similar to Rick and his videos."
P1. Characters stay simple, flat 2D cards. All added quality goes into the WORLD: environments, props, lighting, shaders, effects (478, 480). Semi-realistic props and lighting must never make the characters look 3D (no PBR shading, no 3D rims, no white outline (479) on characters).
480a (owner Dec 3 23:22Z): "You can still make the 3D assets yourself, but I'm giving you permission to get the assets externally if they're sufficient enough." + 23:22:54Z: "There's no default in this scenario. Whatever works." No default between building and downloading: per asset, use whichever gives the better result.


ADDENDUM Dec 4 2026 (owner 07:19Z, rule 517): NO CREDITS. Only CC0/public-domain assets or our own builds may appear in videos; no attribution lines in post text. CC-BY models are look reference only.
