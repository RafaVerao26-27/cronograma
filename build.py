#!/usr/bin/env python3
"""Gera index.html a partir de template.html + dados.json.

Uso: python3 build.py
dados.json = {"eventos":[...], "sugestoes":[...], "news":[...], "atualizado":"AAAA-MM-DD HH:MM"}
Cada item de eventos/sugestoes/news deve ter os campos do documento do banco da página + "id".
"""
import json, pathlib
base = pathlib.Path(__file__).parent
dados = json.loads((base / "dados.json").read_text(encoding="utf-8"))
for k in ("eventos", "sugestoes", "news"):
    dados.setdefault(k, [])
blob = json.dumps(dados, ensure_ascii=False).replace("<", "\\u003c")
html = (base / "template.html").read_text(encoding="utf-8").replace("__DADOS__", blob, 1)
(base / "index.html").write_text(html, encoding="utf-8")
print(f"index.html gerado: {len(dados['eventos'])} eventos, {len(dados['sugestoes'])} sugestões, {len(dados['news'])} notícias")
