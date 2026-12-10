"""Writing wiki content as JSON files in the layout of `wiki/content/`.

The serialization is canonical (field order of the models, defaults left out,
two-space indent, Ukrainian letters kept, LF line endings on every platform;
`.gitattributes` keeps the committed files LF too), so exporting unchanged
content reproduces the committed files byte for byte.
"""

import json
from pathlib import Path

from pydantic import BaseModel

from wiki.loader import AGENTS_DIR, ATTRIBUTES_FILE, WikiContent


def dump_model(model: BaseModel) -> dict:
    return model.model_dump(mode="json", exclude_defaults=True)


def to_json(data: object) -> str:
    return json.dumps(data, ensure_ascii=False, indent=2) + "\n"


def agent_file_name(key: str) -> str:
    return f"{key.lower()}.json"


def write_content(content: WikiContent, directory: Path, *, prune: bool = False) -> list[Path]:
    """Write `attributes.json` and one file per agent; return the written paths.

    With `prune`, agent files that are not part of `content` are deleted.
    """
    agents_dir = directory / AGENTS_DIR.name
    agents_dir.mkdir(parents=True, exist_ok=True)
    attributes_path = directory / ATTRIBUTES_FILE.name
    attributes_path.write_text(
        to_json([dump_model(attribute) for attribute in content.attributes]),
        encoding="utf-8",
        newline="\n",
    )
    written = [attributes_path]
    for agent in content.agents:
        path = agents_dir / agent_file_name(agent.key)
        path.write_text(to_json(dump_model(agent)), encoding="utf-8", newline="\n")
        written.append(path)
    if prune:
        keep = {path.name for path in written[1:]}
        for stale in agents_dir.glob("*.json"):
            if stale.name not in keep:
                stale.unlink()
    return written
