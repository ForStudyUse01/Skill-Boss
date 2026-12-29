---
name: design-md
description: Use when building or restyling any UI, page, component or landing page, or when the user says "look like <brand>", "style of <site>", or asks for a design system. Picks a ready-made DESIGN.md (tokens, type, color, spacing, components) from a local library of ~130 real sites.
---

# design-md

Library: `~/.claude/skills/design-md/library/design-md/<brand>/DESIGN.md` (source: github.com/VoltAgent/awesome-design-md).

1. List brands: `ls ~/.claude/skills/design-md/library/design-md`.
2. User names a brand or style: read that brand's `DESIGN.md`. No brand named: pick the closest 1-2 to the product's tone and say which.
3. Follow its tokens, type, color, spacing and component rules when writing the UI. Do not copy logos, text or brand assets.
4. Project wants to keep it: copy the file to the project root as `DESIGN.md`.
5. Update the library: `git -C ~/.claude/skills/design-md/library pull`.


If that local folder does not exist, fetch the brand's DESIGN.md from https://github.com/VoltAgent/awesome-design-md/tree/HEAD/design-md
