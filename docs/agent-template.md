# Agent page template

The agreed structure and content rules for an agent's pages in `/characters`.
An agent is one JSON data file in [`wiki/content/agents/`](../wiki/content/agents/),
validated by the models in [`wiki/models.py`](../wiki/models.py). The reference
agent is Alice: [`wiki/content/agents/alice.json`](../wiki/content/agents/alice.json).

Ukrainian strings in quotes («…») are the exact texts users see.

## How an agent is navigated

- Choosing an agent opens its main page: the first page of «Основна інформація».
- The select menu under the embed switches between the agent's **sections**
  and stays visible on every section page.
- Pagination buttons switch the **pages** inside a section.
- Page counts are not the same for every agent. A simple mechanic can be one
  page, a complex one can be split into several. Do not pad an agent to match
  Alice, and do not force Alice's mechanics onto other agents.

## Page conventions

| Part | Rule |
|---|---|
| Title | A page has only its short name (`"name": "Огляд"`). The builder turns it into «Основна інформація: Огляд — 1/2»; the number appears only in multi-page sections. Never write page numbers by hand. |
| Tab | A section's `label` and `summary` become the select option «<summary> — N сторінок» with the real page count and the right plural form. |
| Author | `author_name` (the agent's Ukrainian name), `author_icon_url` (the agent's message icon) and `wiki_url` (the agent's Fandom page). |
| Thumbnail, color | `thumbnail_url` (the agent icon); `color` only if it differs from the attribute color in `config.json`. |
| Footer | The project footer (`add_default_footer`). |
| Images | Upload to Cloudinary and use `res.cloudinary.com` links. Never use Discord attachment links (`media.discordapp.net`, `cdn.discordapp.com/attachments`): they are signed and expire. Alice's first pages still use `i.imgur.com`; move them when those pages are revised. |
| Fields | Inline fields for short facts (rank, attribute, …), full-width fields for explanations. |
| Unknown data | Leave the field out instead of writing «Невідомо». |
| Custom emoji | `<:Name:id>` markup of emoji the bot can use. |
| Limits | Title 256, description 4096, 25 fields, field name 256 / value 1024, 6000 characters per embed, select option texts 100. [`tests/test_navigation_tree.py`](../tests/test_navigation_tree.py) checks the whole tree, including page numbers and image links. |

## Sections and pages

### 1. «Основна інформація» (basic info)

**«Огляд»** — the agent's main page.

- 2–4 sentences: who the agent is, their faction, their story or professional
  role, and their combat role. Not a full biography.
- Fields: rank, attribute, specialty, faction, damage type (if it matters),
  combat role, signature W-Engine, release date or version, and how to obtain
  the agent (if relevant).

**«Характеристики»** (stats)

- Stats at max level with explicit conditions, for example «Рівень 60, Core
  Skill F, без W-Engine та Drive Discs».
- HP, ATK, DEF, Impact, CRIT Rate, CRIT DMG, Anomaly Mastery, Anomaly
  Proficiency, PEN Ratio, Energy Regen.
- If sources show different numbers because of Core Skill or other passive
  bonuses, explain why.

### 2. «Бойові механіки» (combat mechanics)

A separate section from skills. Skills answer "what does this button do?";
combat mechanics answer "how does the whole kit work together?".

**«Стиль гри»** — the main role, the main resource, the main damage source, and
a simple numbered rotation that a first-time player can follow.

**One page per unique mechanic** — for each important mechanic: the maximum
resource, how it is gained, what it is spent on, how much it costs, and what
happens at different charge levels. Alice has «Blade Etiquette та Starshine
Waltz» and «Polarized Assault і Disorder»; another agent's pages can be
completely different.

**«Potential Vision» (optional)** — only for agents that have Potential Vision
in the game (Rina: «Big Cleanup» I–VI). One page: what the levels unlock, how
they are obtained and what they cost, and how the new mechanic fits the
rotation. The new skills and their multipliers go to the «Awakened Potential»
page of «Навички».

### 3. «Навички» (skills)

One page per standard ZZZ category: Basic Attack, Dodge, Assist, Special
Attack, Chain Attack / Ultimate, Core Skill. A complex category may be split
further. An agent with Potential Vision gets one more page, «Awakened
Potential», after Core Skill.

For each skill:

- the name;
- a short description: what the agent does and what damage it deals;
- the key mechanic or condition;
- when relevant: Energy cost, resource cost, invulnerability, Perfect Dodge,
  extra effects.

Do not copy the in-game text verbatim.

Multipliers: only the key ones at max skill level, so they do not bury the
description. Format:

```text
<Skill> Lv.12:
<Stage> — <multiplier>%
```

Full tables for all 12 levels do not go into the main embed; a separate
multiplier page or submenu may come later.

The Core Skill page separates **Core Passive** and **Additional Ability**.
Always give the Additional Ability's activation condition (for example, «якщо
в загоні є інший Anomaly або Support агент»), summarize the effects, and list
the stat bonuses of Core Skill F (Base ATK, Anomaly Mastery, Impact, CRIT, …).

### 4. «Mindscape Cinema»

Three pages: «M1–M2», «M3–M4», «M5–M6». For each Mindscape:

- «M1 — <Name>»;
- the mechanical effect;
- «Практичний вплив»: one sentence on what it really changes in play, because
  official descriptions are often very technical.

M3 and M5 that only raise skill levels get one line, for example «Підвищує
рівень Basic Attack, Dodge, Assist, Special Attack та Chain Attack на 2».

### 5. «Прокачування» (progression)

Not just a list of materials, but how they are used:

| Page | Content |
|---|---|
| «Рівень агента» | EXP materials and Denny for levels 1 → 60. |
| «Promotion» | Level-cap materials, optionally split by level (Lv.10 … Lv.50). |
| Skills | Materials for all five core skills; optionally the cost of one skill 1 → 12. |
| Core Skill | Higher Dimensional Data, the weekly boss material, and Denny for A → F. |
| «Загальна вартість» | Everything needed to max the agent. One of the most useful pages. |

Pages may be merged: Alice has «Навички та Core Skill» on one page, so her
section has four pages. Write amounts as `<Material> ×N`. Agent leveling
itself costs only EXP materials, no Denny; the signature W-Engine and Drive
Discs are not part of this section.

### 6. «Профіль» (profile)

| Page | Content |
|---|---|
| «Біографія» | Origin, family, education or profession, role in the faction, personality, interests, key story links. 2–4 short paragraphs, no big spoilers. |
| «Особисті дані» | Only known fields: full name, gender, species / Thiren, breed, height, birthday, age, faction, school, profession, family, specialization. |
| «Озвучення» | Voice actors: Chinese, English, Japanese, Korean; mention actor changes. Outfits can go here if there are few (Alice: «Озвучення та костюми»). |
| «Медіа» | Official media (Agent Record, Character Teaser, Character Demo, Official Page, EP) as Discord **link buttons**, not long URLs in the text. For each: official name, type, official link. |

Give the media page a `links` list: up to five `{"label", "url"}` items,
shown as link buttons under the page. Check that every video is on the official channel
before adding it.

## Text style

- Ukrainian text. Official English names of skills, mechanics, materials,
  W-Engines, and so on stay in English unless there is an established Ukrainian
  translation (Blade Etiquette, Starshine Waltz, Polarized Assault, Core
  Passive, Additional Ability, Physical Anomaly, Disorder, W-Engine). Players
  can then find the same mechanic in the game. The explanations around them are
  in Ukrainian.
- Compact and informative: no wiki filler, no long copied paragraphs, no
  unnecessary spoilers.
- Take the information from the wiki, not its structure or volume: rewrite it
  in your own words.

## Sources

Priority:

1. The official Zenless Zone Zero / HoYoverse site.
2. HoYoWiki.
3. Game data and reliable databases.
4. Zenless Zone Zero Fandom Wiki.
5. Honey Hunter.
6. Prydwen, Icy Veins, and other guide sites (to explain mechanics).

Fandom is the base source, but verify the numbers: base stats, multipliers,
materials, Core Passive conditions, Mindscapes, release dates, and voice
actors. Never invent data. If sources disagree, explain why or mark the value
as uncertain.

## Adding a new agent

Content:

1. Study the agent's Fandom page and verify the key numbers in reliable
   sources.
2. Identify the unique combat mechanics and design the page tree.
3. Fill the sections: basic info → play style and mechanics → skills →
   Mindscape M1–M6 → progression materials → profile, voice actors, media.
4. Leave out unnecessary information and mark uncertain data.

Data:

1. Create `wiki/content/agents/<key in lower case>.json`; copy `alice.json`
   as a start. Fields:
   - `key` (Latin, unique, e.g. `Aria`), `name` (Ukrainian name), `attribute`
     (a key from [`wiki/content/attributes.json`](../wiki/content/attributes.json)),
     `aliases` (Ukrainian and English search terms, unique across agents);
   - optional `rank`, `specialty`, `faction`, `color`;
   - `author_name`, `author_icon_url`, `thumbnail_url`, `wiki_url`;
   - `list_label` (option in the attribute list), `list_summary` (one line on
     the attribute page), optional `list_emoji` and `list_title`;
   - `placeholder` («Оберіть розділ про …...»);
   - `sections`: each with a unique `key` (`<Key><Section>`, e.g.
     `AriaSkills`), `label`, `summary` and `pages`; a page has `name` and at
     least one of `description`, `fields` (`name`, `value`, `inline`),
     `image`; optionally `links`.
2. No code changes: the attribute list, the agent page, the route, the
   autocomplete and the navigation buttons come from the file. A new attribute
   is one more entry in `attributes.json` (plus its color in `config.json →
   bot.color.attribute_colors`).
3. Run the checks: `tests/test_wiki_models.py` validates every data file and
   `tests/test_navigation_tree.py` walks the new agent (Discord limits, page
   numbers, images, routes).
4. Check the pages in Discord.

Keep multipliers apart from the skill descriptions (by level, damage, daze),
so that a multiplier page can be added later without rewriting the
descriptions.

## Alice: reference tree and status

| Section | Pages | Status |
|---|---|---|
| «Основна інформація» | «Огляд» · «Характеристики» | Filled. |
| «Бойові механіки» | «Стиль гри» · «Blade Etiquette та Starshine Waltz» · «Polarized Assault і Disorder» | Filled. |
| «Навички» | «Basic Attack» · «Dodge» · «Assist» · «Special Attack» · «Chain Attack / Ultimate» · «Core Skill» | Filled (key multipliers at Lv.12). |
| «Mindscape Cinema» | «M1–M2» · «M3–M4» · «M5–M6» | Filled. |
| «Прокачування» | «Рівень агента» · «Promotion» · «Навички та Core Skill» · «Загальна вартість» | Filled. |
| «Профіль» | «Біографія» · «Особисті дані» · «Озвучення та костюми» · «Медіа» | Filled; media as link buttons. |
