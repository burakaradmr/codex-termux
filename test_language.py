import os
import unittest
from unittest.mock import patch
import ct_language as lang


class LanguageTests(unittest.TestCase):
    def test_android_locale(self):
        for locale, expected in [("tr-TR", "tr"), ("en-US", "en"), ("fr-FR", "en")]:
            with self.subTest(locale=locale), patch.dict(os.environ, {"LANG": "en_US.UTF-8", "LC_ALL": "C.UTF-8"}, clear=True), \
                    patch.object(lang.subprocess, "check_output", return_value=locale):
                self.assertEqual(lang.language(), expected)

    def test_overrides(self):
        with patch.dict(os.environ, {"LC_MESSAGES": "tr_TR.UTF-8"}, clear=True):
            self.assertEqual(lang.language(), "tr")
            os.environ["CODEX_TERMUX_LANG"] = "en"
            self.assertEqual(lang.language(), "en")

    def test_missing_android_locale(self):
        with patch.dict(os.environ, {}, clear=True), patch.object(lang.subprocess, "check_output", side_effect=OSError):
            self.assertEqual(lang.language(), "en")
            os.environ["LANG"] = "tr_TR.UTF-8"
            self.assertEqual(lang.language(), "tr")
