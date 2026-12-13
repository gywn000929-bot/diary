#!/usr/bin/env python3
"""entries/*.md 를 읽어 template.html 에 넣고 index.html 을 만들어요."""
import json, pathlib, re

root = pathlib.Path(__file__).parent
entries = []
for p in sorted((root / "entries").glob("*.md")):
    text = p.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", text, re.S)
    meta, body = ({}, text) if not m else (dict(
        (k.strip(), v.strip()) for k, v in (l.split(":", 1) for l in m.group(1).splitlines() if ":" in l)
    ), m.group(2))
    meta.setdefault("date", p.stem)
    meta["body"] = body.strip()
    entries.append(meta)

data = json.dumps(entries, ensure_ascii=False).replace("</", "<\\/")
html = (root / "template.html").read_text(encoding="utf-8").replace("/*DIARY_DATA*/", data)
(root / "index.html").write_text(html, encoding="utf-8")
print(f"index.html: {len(entries)} entries")
