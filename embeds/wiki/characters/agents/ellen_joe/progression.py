"""Ellen Joe: progression section (materials needed to level her up).

Sources: Fandom `Ellen Joe` (rendered Stats & Promotions, Skill Enhancement and
Core Skill Enhancement tables), the material item pages, and the shared cost
templates. Leveling itself costs no Denny; W-Engine and Drive Discs are not
included.
"""

from embeds.wiki.characters.sections import section

from .common import field, page

LEVEL = page(
    "Рівень агента",
    "Рівні 1 → 60 потребують **900 000 EXP**. Між рівнями 10, 20, 30, 40 і 50 "
    "потрібна Promotion (наступна сторінка).",
    fields=(
        field("Матеріали", "Senior Investigator Log ×300 (по 3 000 EXP)"),
    ),
)

PROMOTION = page(
    "Promotion",
    "Матеріали для підвищення рівневого ліміту (Attack Certification Seals з "
    "Combat Simulation — Attack Drill).",
    fields=(
        field("Lv.10", "Basic Attack Certification Seal ×4\nDenny ×24 000", inline=True),
        field("Lv.20", "Advanced Attack Certification Seal ×12\nDenny ×56 000", inline=True),
        field("Lv.30", "Advanced Attack Certification Seal ×20\nDenny ×120 000", inline=True),
        field("Lv.40", "Pioneer's Certification Seal ×10\nDenny ×200 000", inline=True),
        field("Lv.50", "Pioneer's Certification Seal ×20\nDenny ×400 000", inline=True),
        field(
            "Разом",
            "Basic Attack Certification Seal ×4\n"
            "Advanced Attack Certification Seal ×32\n"
            "Pioneer's Certification Seal ×30\n"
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
            "Basic Freeze Chip ×5\nAdvanced Freeze Chip ×15\n"
            "Specialized Freeze Chip ×50\nHamster Cage Pass ×1\nDenny ×500 000",
            inline=True,
        ),
        field(
            "Усі 5 навичок",
            "Basic Freeze Chip ×25\nAdvanced Freeze Chip ×75\n"
            "Specialized Freeze Chip ×250\nHamster Cage Pass ×5\nDenny ×2 500 000",
            inline=True,
        ),
        field(
            "Core Skill до F",
            "Higher Dimensional Data: Murderous Obituary ×60 (Expert Challenge: "
            "Notorious - Dullahan)\n"
            "Ferocious Grip ×9 (Notorious Hunt: Newborn Dead End Butcher)\n"
            "Denny ×405 000",
        ),
        field(
            "Core Skill за рівнями",
            "A (Lv.15): Denny ×5 000\n"
            "B (Lv.25): Murderous Obituary ×2 · Denny ×12 000\n"
            "C (Lv.35): Murderous Obituary ×4 · Denny ×28 000\n"
            "D (Lv.45): Murderous Obituary ×9 · Ferocious Grip ×2 · Denny ×60 000\n"
            "E (Lv.55): Murderous Obituary ×15 · Ferocious Grip ×3 · Denny ×100 000\n"
            "F (Lv.60): Murderous Obituary ×30 · Ferocious Grip ×4 · Denny ×200 000",
        ),
    ),
)

TOTAL = page(
    "Загальна вартість",
    "Усе для рівня 60, усіх навичок 12 і Core Skill F (без W-Engine, Drive "
    "Discs і Potential Vision).",
    fields=(
        field("EXP", "Senior Investigator Log ×300", inline=True),
        field(
            "Promotion",
            "Basic Attack Certification Seal ×4\n"
            "Advanced Attack Certification Seal ×32\n"
            "Pioneer's Certification Seal ×30",
            inline=True,
        ),
        field(
            "Навички",
            "Basic Freeze Chip ×25\nAdvanced Freeze Chip ×75\n"
            "Specialized Freeze Chip ×250\nHamster Cage Pass ×5",
            inline=True,
        ),
        field(
            "Core Skill",
            "Higher Dimensional Data: Murderous Obituary ×60\nFerocious Grip ×9",
            inline=True,
        ),
        field(
            "Denny",
            "×3 705 000 (Promotion 800 000 + навички 2 500 000 + Core Skill 405 000)",
        ),
    ),
)

SECTION = section(
    key="EllenProgression",
    label="Прокачування",
    summary="Матеріали й розвиток",
    pages=(LEVEL, PROMOTION, SKILLS_AND_CORE, TOTAL),
)
