#!/usr/bin/env python3
"""Puts Duende Mini and its sounds together in one file, ../docs/duende-mini/index.html. Run: python3 build.py"""
import base64, json, pathlib
HERE = pathlib.Path(__file__).resolve().parent; TAG = '<script src="../data/palos.js"></script>'
html = (HERE / "index.html").read_text(encoding="utf-8"); assert TAG in html
hits = {f"hit:{f.parent.name}/{f.name}": base64.b64encode(f.read_bytes()).decode() for f in sorted((HERE / "sounds").rglob("*.flac"))}
html = html.replace(TAG, "<script>/* palos (A Compás, AGPL-3.0) */\n" + (HERE / "palos.js").read_text(encoding="utf-8") + "\nwindow.EMBED = " + json.dumps(hits, separators=(",", ":")) + ";</script>")
out = HERE.parent / "docs/duende-mini/index.html"; out.write_text(html, encoding="utf-8"); print(f"{len(hits)} sounds, {len(html) / 1e6:.1f} MB")
