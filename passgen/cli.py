"""Terminal version."""
from . import APP_AUTHOR, core
from .i18n import Translator, available_languages


def _ask_yes(tr, key):
    return input(f"{tr.t(key)}: ").strip().lower() == tr.t("cli_yes_chars")


def run(lang="en"):
    langs = available_languages()
    if lang not in langs:
        lang = "en"
    tr = Translator(lang)
    print(tr.t("cli_banner", app=tr.t("app_title"), author=APP_AUTHOR))
    while True:
        try:
            length = int(input(f"{tr.t('cli_length')}: "))
            break
        except ValueError:
            print(tr.t("cli_invalid_number"))
    upper = _ask_yes(tr, "cli_uppercase")
    digits = _ask_yes(tr, "cli_digits")
    symbols = _ask_yes(tr, "cli_symbols")
    try:
        pwd = core.generate(length, True, upper, digits, symbols)
    except ValueError as e:
        key = {"length": "error_length", "length_short": "error_length_short"}.get(str(e), "error_no_types")
        print(tr.t(key, min=core.MIN_LENGTH, max=core.MAX_LENGTH, n=1 + int(upper) + int(digits) + int(symbols)))
        return
    print(tr.t("cli_result"), pwd)
