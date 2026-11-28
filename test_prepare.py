import csv
import json
from pathlib import Path
import unittest

from prepare import challenge_items


class ChallengeSplitTests(unittest.TestCase):
    def test_splits_partition_the_published_selection(self):
        data = Path(__file__).resolve().parent
        manifest = json.loads((data / "selection_manifest.json").read_text(encoding="utf-8"))
        roles = json.loads((data / "challenge_splits.json").read_text(encoding="utf-8"))
        with (data / "selected_ids.csv").open(encoding="utf-8-sig", newline="") as stream:
            published = {row["official_id"] for row in csv.DictReader(stream)}

        seen = set()
        for split in ("train", "test"):
            with self.subTest(split=split):
                selected = {item["id"] for item in challenge_items(manifest["items"], split)}
                self.assertEqual(selected, set(roles[split]))
                self.assertEqual(len(selected), 25)
                self.assertTrue(seen.isdisjoint(selected))
                seen.update(selected)
        self.assertEqual(seen, published)
