import os
import unittest
from unittest.mock import patch
import ct_language as lang


class LanguageTests(unittest.TestCase):
    def test_english_default_even_with_turkish_locale(self):
        env = dict.fromkeys(("LANG", "LC_ALL", "LC_MESSAGES"), "tr_TR.UTF-8")
        with patch.dict(os.environ, env, clear=True):
            self.assertEqual(lang.language(), "en")

    def test_turkish_opt_in(self):
        for value in ("tr", "TR", "tr-TR", "tr_TR.UTF-8"):
            with patch.dict(os.environ, CODEX_TERMUX_LANG=value):
                self.assertEqual(lang.language(), "tr")

    def test_english_fallback(self):
        for value in ("en", "", "fr"):
            with patch.dict(os.environ, CODEX_TERMUX_LANG=value):
                self.assertEqual(lang.language(), "en")
