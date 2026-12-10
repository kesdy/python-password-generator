"""Tkinter GUI (no extra dependencies)."""
import tkinter as tk
from tkinter import ttk

from . import APP_AUTHOR, core
from .i18n import Translator, available_languages


class App(tk.Tk):
    def __init__(self, lang="en"):
        super().__init__()
        self.tr = Translator(lang)
        self.langs = available_languages()
        self.minsize(460, 560)
        self.resizable(False, False)

        self.var_length = tk.IntVar(value=16)
        self.var_lower = tk.BooleanVar(value=True)
        self.var_upper = tk.BooleanVar(value=True)
        self.var_digits = tk.BooleanVar(value=True)
        self.var_symbols = tk.BooleanVar(value=True)
        self.var_ambig = tk.BooleanVar(value=False)
        self.var_count = tk.IntVar(value=1)
        self.var_password = tk.StringVar()
        self.var_lang = tk.StringVar()
        self.show_pw = True
        self.status_key = None
        self.msg_state = None  # (key, kwargs) of last message

        self._build()
        self._apply_texts()
        self.generate()

    # ---------- UI ----------
    def _build(self):
        pad = {"padx": 14, "pady": 4}
        top = ttk.Frame(self)
        top.pack(fill="x", **pad)
        self.lbl_lang = ttk.Label(top)
        self.lbl_lang.pack(side="left")
        self.cmb_lang = ttk.Combobox(top, state="readonly", width=14,
                                     values=[f"{n} ({c})" for c, n in self.langs.items()])
        self.cmb_lang.set(f"{self.langs.get(self.tr.lang, self.tr.lang)} ({self.tr.lang})")
        self.cmb_lang.pack(side="right")
        self.cmb_lang.bind("<<ComboboxSelected>>", self._on_lang)

        self.lbl_pw = ttk.Label(self, font=("", 10, "bold"))
        self.lbl_pw.pack(anchor="w", **pad)
        row = ttk.Frame(self)
        row.pack(fill="x", **pad)
        self.ent = ttk.Entry(row, textvariable=self.var_password, font=("Consolas", 13), state="readonly")
        self.ent.pack(side="left", fill="x", expand=True, ipady=4)
        self.btn_show = ttk.Button(row, width=8, command=self._toggle_show)
        self.btn_show.pack(side="left", padx=(6, 0))

        self.bar = ttk.Progressbar(self, maximum=128, length=200)
        self.bar.pack(fill="x", **pad)
        self.lbl_strength = ttk.Label(self)
        self.lbl_strength.pack(anchor="w", padx=14)

        lf = ttk.Frame(self)
        lf.pack(fill="x", **pad)
        self.lbl_length = ttk.Label(lf)
        self.lbl_length.pack(side="left")
        self.lbl_len_val = ttk.Label(lf, width=4, anchor="e")
        self.lbl_len_val.pack(side="right")
        ttk.Scale(self, from_=core.MIN_LENGTH, to=64, variable=self.var_length,
                  command=self._on_length).pack(fill="x", **pad)

        self.chk = {}
        for key, var in (("lowercase", self.var_lower), ("uppercase", self.var_upper),
                         ("digits", self.var_digits), ("symbols", self.var_symbols),
                         ("exclude_ambiguous", self.var_ambig)):
            c = ttk.Checkbutton(self, variable=var, command=self.generate)
            c.pack(anchor="w", padx=14, pady=1)
            self.chk[key] = c

        cf = ttk.Frame(self)
        cf.pack(fill="x", **pad)
        self.lbl_count = ttk.Label(cf)
        self.lbl_count.pack(side="left")
        ttk.Spinbox(cf, from_=1, to=20, width=5, textvariable=self.var_count).pack(side="left", padx=8)

        bf = ttk.Frame(self)
        bf.pack(fill="x", **pad)
        self.btn_gen = ttk.Button(bf, command=self.generate)
        self.btn_gen.pack(side="left", fill="x", expand=True, padx=(0, 4))
        self.btn_copy = ttk.Button(bf, command=self.copy)
        self.btn_copy.pack(side="left", fill="x", expand=True)

        self.lbl_msg = ttk.Label(self, foreground="#c0392b")
        self.lbl_msg.pack(anchor="w", padx=14)

        hf = ttk.Frame(self)
        hf.pack(fill="x", **pad)
        self.lbl_hist = ttk.Label(hf, font=("", 10, "bold"))
        self.lbl_hist.pack(side="left")
        self.btn_clear = ttk.Button(hf, command=lambda: self.history.delete(0, "end"))
        self.btn_clear.pack(side="right")
        self.history = tk.Listbox(self, height=5, font=("Consolas", 10))
        self.history.pack(fill="both", expand=True, padx=14, pady=(0, 6))
        self.history.bind("<Double-Button-1>", self._pick_history)

        ttk.Label(self, text=f"© {APP_AUTHOR}", foreground="#888").pack(pady=(0, 8))

    def _apply_texts(self):
        t = self.tr.t
        self.title(t("app_title"))
        self.lbl_lang.config(text=t("language"))
        self.lbl_pw.config(text=t("password"))
        self.btn_show.config(text=t("hide") if self.show_pw else t("show"))
        self.lbl_length.config(text=t("length"))
        for key, c in self.chk.items():
            c.config(text=t(key))
        self.lbl_count.config(text=t("count"))
        self.btn_gen.config(text=t("generate"))
        self.btn_copy.config(text=t("copy"))
        self.lbl_hist.config(text=t("history"))
        self.btn_clear.config(text=t("clear_history"))
        self._update_strength()
        self._show_msg()

    # ---------- events ----------
    def _on_lang(self, _e=None):
        code = self.cmb_lang.get().rsplit("(", 1)[-1].rstrip(")")
        self.tr.set_language(code)
        self._apply_texts()

    def _on_length(self, _v=None):
        self.lbl_len_val.config(text=str(self.var_length.get()))
        self.generate()

    def _toggle_show(self):
        self.show_pw = not self.show_pw
        self.ent.config(show="" if self.show_pw else "•")
        self.btn_show.config(text=self.tr.t("hide") if self.show_pw else self.tr.t("show"))

    def _pick_history(self, _e=None):
        sel = self.history.curselection()
        if sel:
            self.var_password.set(self.history.get(sel[0]))
            self.copy()

    def _opts(self):
        return dict(lower=self.var_lower.get(), upper=self.var_upper.get(),
                    digits=self.var_digits.get(), symbols=self.var_symbols.get(),
                    exclude_ambiguous=self.var_ambig.get())

    def generate(self):
        length = int(self.var_length.get())
        self.lbl_len_val.config(text=str(length))
        try:
            count = max(1, min(20, int(self.var_count.get())))
        except (tk.TclError, ValueError):
            count = 1
        try:
            pwds = [core.generate(length, **self._opts()) for _ in range(count)]
        except ValueError as e:
            key = {"length": "error_length", "length_short": "error_length_short"}.get(str(e), "error_no_types")
            self.msg_state = (key, {"min": core.MIN_LENGTH, "max": core.MAX_LENGTH, "n": sum(self._opts()[k] for k in ("lower","upper","digits","symbols"))})
            self._show_msg()
            return
        self.msg_state = None
        self._show_msg()
        self.var_password.set(pwds[0])
        for p in reversed(pwds):
            self.history.insert(0, p)
        self.history.delete(50, "end")
        self._update_strength()

    def _update_strength(self):
        bits = core.entropy_bits(int(self.var_length.get()), **self._opts())
        self.bar["value"] = bits
        self.lbl_strength.config(text=f"{self.tr.t('strength')}: {self.tr.t(core.strength_key(bits))} - "
                                      f"{self.tr.t('entropy', bits=bits)}")

    def _show_msg(self):
        if self.msg_state:
            key, kw = self.msg_state
            self.lbl_msg.config(text=self.tr.t(key, **kw))
        else:
            self.lbl_msg.config(text="")

    def copy(self):
        pw = self.var_password.get()
        if pw:
            self.clipboard_clear()
            self.clipboard_append(pw)
            self.msg_state = None
            self.lbl_msg.config(text=self.tr.t("copied"), foreground="#27ae60")
            self.after(1800, lambda: (self.lbl_msg.config(text="", foreground="#c0392b"), self._show_msg()))


def run(lang="en"):
    App(lang).mainloop()
