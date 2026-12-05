import unittest

from app.main import main


class AppMainTest(unittest.TestCase):
    def test_main_returns_success(self) -> None:
        self.assertEqual(main(), 0)


if __name__ == "__main__":
    unittest.main()
