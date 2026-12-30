import unittest
from unittest.mock import patch, Mock
import assistant as app


class TestAssistant(unittest.TestCase):
    def test_routes(self):
        cases = {
            "reverse": ["bhai string ulti kr", "python me text reverse karo"],
            "unique": ["list se duplicates hata", "unique elements chahiye"],
            "palindrome": ["palindrome check kro", "palindrom ka code"],
            "frequency": ["har item kitni baar aaya", "freq nikal"],
            "sort": ["list sort krde", "ascending order me karo"],
            None: ["help", "Java me sort", "reverse aur sort", "sort mat karo"],
        }
        for key, prompts in cases.items():
            for prompt in prompts:
                with self.subTest(prompt=prompt):
                    self.assertEqual(app.classify(prompt), key)

    def test_static_examples(self):
        # Only execute checked-in examples, never model output or user input.
        scope = {}
        for _, code in app.EXAMPLES.values():
            exec(code, scope)
        self.assertEqual(scope["reverse"]("hello"), "olleh")
        self.assertEqual(scope["unique"]([2, 1, 2]), [2, 1])
        self.assertTrue(scope["palindrome"]("Nurses run!"))
        self.assertFalse(scope["palindrome"]("hello"))
        self.assertEqual(scope["frequency"]("aba"), {"a": 2, "b": 1})
        self.assertEqual(scope["sort_items"]([3, -1]), [-1, 3])

    def test_online_mock(self):
        sdk = Mock()
        sdk.Adaption.return_value.responses.create.return_value.output_text = "demo"
        with patch.dict("sys.modules", adaption=sdk), patch.dict("os.environ", ADAPTION_API_KEY="test"):
            self.assertEqual(app.answer("hello", True), "demo")

    def test_missing_key(self):
        with patch.dict("os.environ", clear=True), self.assertRaises(SystemExit):
            app.answer("hello", True)
