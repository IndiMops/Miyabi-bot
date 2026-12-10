"""Rina: progression section (materials needed to level her up).

Sources: Fandom (Agent EXP Material, Module:Agent Promotions and Stats,
Template:Skill Enhancement with chipType = Shock, Template:Core Skill
Enhancement with Rina's materials). Core Skill material totals match
Mobalytics and Dexerto (search snippets). Leveling itself costs no Denny;
W-Engine, Drive Discs, and Potential Vision are not included.
"""

from embeds.wiki.characters.sections import section

from .common import field, page

LEVEL = page(
    "Рівень агента",
    "Рівні 1 → 60 потребують **900 000 EXP**. Між рівнями 10, 20, 30, 40 і 50 "
    "потрібна Promotion (наступна сторінка).",
    fields=(
        field("Матеріали", "Senior Investigator Log ×300 (по 3 000 EXP)"),
        field(
            "За діапазонами",
            "1 → 10: ×2\n10 → 20: ×8\n20 → 30: ×20\n30 → 40: ×45\n40 → 50: ×75\n50 → 60: ×150",
        ),
    ),
)

PROMOTION = page(
    "Promotion",
    "Матеріали для підвищення рівневого ліміту (Support Certification Seals).",
    fields=(
        field("Lv.10", "Basic Support Certification Seal ×4\nDenny ×24 000", inline=True),
        field("Lv.20", "Advanced Support Certification Seal ×12\nDenny ×56 000", inline=True),
        field("Lv.30", "Advanced Support Certification Seal ×20\nDenny ×120 000", inline=True),
        field("Lv.40", "Ruler Certification Seal ×10\nDenny ×200 000", inline=True),
        field("Lv.50", "Ruler Certification Seal ×20\nDenny ×400 000", inline=True),
        field(
            "Разом",
            "Basic Support Certification Seal ×4\n"
            "Advanced Support Certification Seal ×32\n"
            "Ruler Certification Seal ×30\n"
            "Denny ×800 000",
            inline=True,
        ),
    ),
)

SKILLS_AND_CORE = page(
    "Навички та Core Skill",
    "П'ять основних навичок: Basic Attack, Dodge, Assist, Special Attack, Chain Attack.",
    fields=(
        field(
            "Одна навичка 1 → 12",
            "Basic Shock Chip ×5\nAdvanced Shock Chip ×15\n"
            "Specialized Shock Chip ×50\nHamster Cage Pass ×1\nDenny ×500 000",
            inline=True,
        ),
        field(
            "Усі 5 навичок",
            "Basic Shock Chip ×25\nAdvanced Shock Chip ×75\n"
            "Specialized Shock Chip ×250\nHamster Cage Pass ×5\nDenny ×2 500 000",
            inline=True,
        ),
        field(
            "Core Skill до F",
            "Higher Dimensional Data: Destructive Advance ×60\nFinale Dance Shoes ×9\n"
            "Denny ×405 000",
        ),
        field(
            "Core Skill за рівнями",
            "A (Lv.15): Denny ×5 000\n"
            "B (Lv.25): Destructive Advance ×2 · Denny ×12 000\n"
            "C (Lv.35): Destructive Advance ×4 · Denny ×28 000\n"
            "D (Lv.45): Destructive Advance ×9 · Finale Dance Shoes ×2 · Denny ×60 000\n"
            "E (Lv.55): Destructive Advance ×15 · Finale Dance Shoes ×3 · Denny ×100 000\n"
            "F (Lv.60): Destructive Advance ×30 · Finale Dance Shoes ×4 · Denny ×200 000",
        ),
    ),
)

TOTAL = page(
    "Загальна вартість",
    "Усе для рівня 60, усіх навичок 12 і Core Skill F (без W-Engine, Drive Discs "
    "і Potential Vision).",
    fields=(
        field("EXP", "Senior Investigator Log ×300", inline=True),
        field(
            "Promotion",
            "Basic Support Certification Seal ×4\n"
            "Advanced Support Certification Seal ×32\n"
            "Ruler Certification Seal ×30",
            inline=True,
        ),
        field(
            "Навички",
            "Basic Shock Chip ×25\nAdvanced Shock Chip ×75\n"
            "Specialized Shock Chip ×250\nHamster Cage Pass ×5",
            inline=True,
        ),
        field(
            "Core Skill",
            "Higher Dimensional Data: Destructive Advance ×60\nFinale Dance Shoes ×9",
            inline=True,
        ),
        field(
            "Denny",
            "×3 705 000 (Promotion 800 000 + навички 2 500 000 + Core Skill 405 000)",
        ),
        field(
            "Potential Vision (окремо)",
            "Potential Silhouette: Rina ×6 (Daily Performance ×6 000 у Logistics Shop)",
        ),
    ),
)

SECTION = section(
    key="AlexandrinaProgression",
    label="Прокачування",
    summary="Матеріали й розвиток",
    pages=(LEVEL, PROMOTION, SKILLS_AND_CORE, TOTAL),
)
