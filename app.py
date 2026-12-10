"""Entry point.  GUI by default; use --cli for the terminal version."""
import argparse
import locale


def default_lang():
    try:
        code = (locale.getlocale()[0] or "").split("_")[0].lower()
    except Exception:
        code = ""
    return code or "en"


def main():
    p = argparse.ArgumentParser(description="Password Generator / Parola Oluşturucu")
    p.add_argument("--cli", action="store_true", help="terminal mode / terminal modu")
    p.add_argument("--lang", default=default_lang(), help="language code, e.g. en, tr")
    args = p.parse_args()

    if args.cli:
        from passgen import cli
        cli.run(args.lang)
        return
    try:
        from passgen import gui
    except ImportError:
        print("tkinter not found, falling back to terminal mode.")
        from passgen import cli
        cli.run(args.lang)
        return
    gui.run(args.lang)


if __name__ == "__main__":
    main()
