"""Gera a variante visual local, sem alterar a pagina publicada.

Uso: python scripts/site/gerar_codex_preview.py
"""

import json
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
SNAPSHOT = RAIZ / "data" / "processed" / "monitoramento_v3.json"
TEMPLATE = AQUI / "template-codex.html"
SAIDA = RAIZ / "docs" / "codex-preview.html"

dados = json.loads(SNAPSHOT.read_text(encoding="utf-8"))
embutido = json.dumps(dados, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
html = TEMPLATE.read_text(encoding="utf-8")

if "__SNAPSHOT_JSON__" not in html:
    raise ValueError("template sem o marcador __SNAPSHOT_JSON__")

SAIDA.write_text(html.replace("__SNAPSHOT_JSON__", embutido), encoding="utf-8")
print(f"{SAIDA.relative_to(RAIZ)}: {SAIDA.stat().st_size / 1024:.1f} KB")
