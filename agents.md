## For AI Assistants

**Start here:** Read `CLAUDE.md` in the project root. It contains 17 behavioral rules.

**Coding standards:** Read `CONVENTIONS.md` when writing code.

**Brand:** Read `brand/brand.md` for voice, audience, visual identity.

---

### Personas — load only what the current task requires

**Product** — `/skills/product/`:
- `@pm` — Requirements, scoping, feature briefs, acceptance criteria

**Design** — `/skills/design/`:
- `@ux` — UX/UI design, interaction specs, accessibility, responsive behavior

**Coding** — `/skills/coding/`:
- `@arch` — Architecture and design decisions
- `@dev` — Implementation (backend + frontend)
- `@guard` — Security and code review
- `@qa` — Testing and quality verification

**Marketing** — `/skills/marketing/`:
- `@video` — Remotion video production, Playwright captures, OG images
- `@writer` — Content writing, newsletters, social copy
- `@seo` — SEO, structured data, discoverability
- `@perf` — Performance marketing, ad campaigns, conversion funnels

**Operations** — `/skills/ops/`:
- `@ops` — Deployment, monitoring, infrastructure, incident response

---

### Workflow

**Building a feature:**
```
@pm → @ux → @arch → @dev → @guard → @qa → @ops
```

**Small fix:** `@dev → @guard`

**Content/marketing:** `@writer → @seo` or `@perf → @writer`

**Skip any step that doesn't apply. Don't load personas you won't use.**
