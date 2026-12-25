import tempfile
import unittest
from pathlib import Path

import bot

CONFIG = {"groups": ["a"], "keywords": ["стол", "ёлка"], "stop_words": ["куплю"]}
POST = {"owner_id": -5, "id": 1, "text": "Продам стол"}


class BotTest(unittest.TestCase):
    def test_word_forms_and_case(self):
        self.assertEqual(bot.find_keywords("СТОЛЫ дубовые", ["стол"]), ["стол"])

    def test_not_inside_word(self):
        self.assertEqual(bot.find_keywords("настольная лампа", ["стол"]), [])

    def test_yo(self):
        self.assertEqual(bot.find_keywords("Елка 2 метра", ["ёлка"]), ["ёлка"])

    def test_stop_word_and_empty(self):
        self.assertEqual(bot.find_keywords("Куплю стол", ["стол"], ["куплю"]), [])
        self.assertEqual(bot.find_keywords("", ["стол", ""]), [])

    def test_no_repeat(self):
        out, seen = [], set()
        self.assertEqual(bot.check(CONFIG, seen, lambda g: [POST], out.append), 1)
        self.assertEqual(bot.check(CONFIG, seen, lambda g: [POST], out.append), 0)
        self.assertIn("https://vk.com/wall-5_1", out[0])

    def test_send_error_is_retried(self):
        def fail(text):
            raise OSError("нет сети")
        seen = set()
        self.assertEqual(bot.check(CONFIG, seen, lambda g: [POST], fail), 0)
        self.assertEqual(seen, set())

    def test_broken_group_does_not_stop(self):
        def fetch(group):
            if group == "bad":
                raise RuntimeError("закрыта")
            return [POST]
        config = dict(CONFIG, groups=["bad", "a"])
        self.assertEqual(bot.check(config, set(), fetch, lambda t: None), 1)

    def test_seen_file(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "seen.json"
            self.assertEqual(bot.load_seen(path), set())
            bot.save_seen(path, {"-5_1"})
            self.assertEqual(bot.load_seen(path), {"-5_1"})


if __name__ == "__main__":
    unittest.main()
