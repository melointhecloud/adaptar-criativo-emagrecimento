#!/usr/bin/env python3
"""Gera a página HTML de revisão (original, versões A e B, diff, raciocínio).

Uso: python3 relatorio.py <ab.json> [--saida DIR]
Lê o mesmo JSON do validar.py (+ meta, decisoes, perguntas, diagnostico.nicho).
Escreve <meta.criativo>__revisao.html em --saida.
"""
import argparse
import json
from pathlib import Path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("json")
    ap.add_argument("--saida")
    a = ap.parse_args()
    jp = Path(a.json)
    d = json.loads(jp.read_text(encoding="utf-8"))
    meta = d.setdefault("meta", {})
    nome = meta.get("criativo") or jp.stem.replace("__ab", "")
    d.setdefault("decisoes", [])
    d.setdefault("perguntas", [])
    tpl = (Path(__file__).resolve().parent / "template_relatorio.html").read_text(encoding="utf-8")
    data = json.dumps(d, ensure_ascii=False).replace("</", "<\\/")
    titulo = f"Revisão da adaptação {meta.get('origem', nome)}"
    html = tpl.replace("__TITLE__", titulo).replace("__DATA__", data)
    saida = Path(a.saida) if a.saida else jp.parent
    saida.mkdir(parents=True, exist_ok=True)
    out = saida / f"{nome}__revisao.html"
    out.write_text(html, encoding="utf-8")
    print("OK:", out)


if __name__ == "__main__":
    main()
