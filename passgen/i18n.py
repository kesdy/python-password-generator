"""JSON based translations. Add a language = drop a new JSON file in /locales."""
import json
from pathlib import Path

LOCALES_DIR = Path(__file__).resolve().parent.parent / "locales"
DEFAULT_LANG = "en"


def available_languages():
    """Return {code: display name} for every locales/*.json file."""
    langs = {}
    for f in sorted(LOCALES_DIR.glob("*.json")):
        try:
            data = json.loads(f.read_text(encoding="utf-8"))
            langs[f.stem] = data.get("_name", f.stem)
        except (OSError, json.JSONDecodeError):
            continue
    return langs


class Translator:
    def __init__(self, lang=DEFAULT_LANG):
        self.fallback = self._load(DEFAULT_LANG)
        self.set_language(lang)

    @staticmethod
    def _load(lang):
        path = LOCALES_DIR / f"{lang}.json"
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return {}

    def set_language(self, lang):
        self.lang = lang if lang in available_languages() else DEFAULT_LANG
        self.data = self._load(self.lang)

    def t(self, key, **kwargs):
        text = self.data.get(key) or self.fallback.get(key) or key
        try:
            return text.format(**kwargs)
        except (KeyError, IndexError):
            return text
