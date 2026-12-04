import unittest
from homework import Homework


class TestHomework(unittest.TestCase):
    def test_homework_creation(self):
        hw = Homework("1", "Git зертханалық", "Ақпараттық жүйелер", "2026-12-10", "Орындалмаған")
        self.assertEqual(hw.hw_id, "1")
        self.assertEqual(hw.title, "Git зертханалық")
        self.assertEqual(hw.subject, "Ақпараттық жүйелер")
        self.assertEqual(hw.deadline, "2026-12-10")
        self.assertEqual(hw.status, "Орындалмаған")

    def test_homework_display(self):
        hw = Homework("2", "SQL жобасы", "Деректер қоры", "2026-12-15", "Орындалған")
        result = hw.display()
        self.assertIn("SQL жобасы", result)
        self.assertIn("Деректер қоры", result)


if __name__ == "__main__":
    unittest.main()