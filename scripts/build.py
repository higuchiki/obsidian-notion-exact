#!/usr/bin/env python3
"""src/ の2つのCSSをつないで theme.css を作る。使い方：python3 scripts/build.py"""
from pathlib import Path

root = Path(__file__).resolve().parent.parent
base = (root / "src/obsidianotion-2.0.4.css").read_text(encoding="utf-8")
ours = (root / "src/notion-exact.css").read_text(encoding="utf-8")
head = (
    "/* Notion Exact 1.0.0\n"
    "   前半：Obsidianotion 2.0.4（Diego Eis, https://github.com/diegoeis/obsidianotion, Unlicense）そのまま\n"
    "   後半：Notionの実測値に合わせた差分（src/notion-exact.css） */\n"
)
(root / "theme.css").write_text(head + base + "\n\n" + ours, encoding="utf-8")
print("theme.css を作りました")
