"""The data models must describe every code-defined agent without loss.

Removed together with the agent packages once they are migrated to data
files (plan task C4).
"""

import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "export_wiki_agents.py"


def load_script():
    spec = importlib.util.spec_from_file_location("export_wiki_agents", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ExportTests(unittest.TestCase):
    def test_every_agent_round_trips_through_the_data_models(self) -> None:
        exported = load_script().export_all()
        self.assertEqual(
            sorted(exported),
            sorted(["Alice", "Alexandrina", "Aria", "Banyue", "Ellen", "Remielle", "Roxy"]),
        )


if __name__ == "__main__":
    unittest.main()
