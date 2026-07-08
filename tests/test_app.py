import unittest

from my_python_project.app import get_welcome_message


class WelcomeMessageTests(unittest.TestCase):
    def test_welcome_message_contains_project_name(self) -> None:
        self.assertIn("my-python-project", get_welcome_message())


if __name__ == "__main__":
    unittest.main()
