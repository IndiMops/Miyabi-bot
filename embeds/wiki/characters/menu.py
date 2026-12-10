"""The /characters navigation tree.

Only the main page lives in code; the attribute pages and every agent come
from the wiki data files (`wiki/content/`) through `wiki.registry.NavTree`.
"""

import discord

from utils.config import Config
from utils.misc import hex_to_color
from wiki.loader import load_content
from wiki.registry import NavTree, Node, footer


def build_main_page() -> discord.Embed:
    embed = discord.Embed(
        title="Агенти Zenless Zone Zero: Хто вони такі?",
        description=(
            "Агенти — це досвідчені найманці, що спеціалізуються на винищенні "
            "Ефіріалів у Холлоу. У Zenless Zone Zero вони є головними дійовими "
            "персонажами, якими Ви керуєте в бою. Кожен Агент має унікальні бойові "
            "стилі, навички та історію, що допомагають йому ефективно боротися з "
            "ворогами та розкривати таємниці Нового Еріду."
        ),
        color=hex_to_color(Config.PUBLIC.bot.color.default),
    )
    embed.set_thumbnail(
        url="https://static.wikia.nocookie.net/zenless-zone-zero/images/0/0a/Icon_Agents.png/"
    )
    embed.set_image(
        url="https://res.cloudinary.com/z5ozewii/image/upload/v1794582840/8ac5568d973c9381ae29c2798dc34a97_jd5pyz.jpg"
    )
    return footer(embed)


# The shared tree: embeds are singletons, copy one before changing it per user.
CharactersMainEmbeds = NavTree(
    Node(embed=build_main_page(), placeholder="Оберіть атрибут агента..."),
    load_content(),
)
