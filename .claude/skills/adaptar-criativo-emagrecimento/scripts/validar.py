#!/usr/bin/env python3
"""Valida e gera as versões A e B do roteiro adaptado.

Uso: python3 validar.py <ab.json> --original <criativo.txt> [--saida DIR] [--forcar]

O JSON traz, por bloco: id, funcao, tipo, original, novo_A, novo_B (+ porque_A/porque_B).
Versão A = direção criativa. Versão B = fiel ao original.
Sem novo_B, valida só a A (também aceita o campo antigo 'novo').

Checagens por versão (ERRO bloqueia, AVISO só informa):
  - blocos[].original, juntos, batem >=97% com o criativo original
  - tamanho do novo: 100%-120% do original em caracteres E palavras
  - termos_origem (produto, mecanismo, ingrediente do original) não aparecem em A nem B;
    termos_universo (cenário do nicho de origem que a A trocou) não aparece na A
  - references/proibicoes.txt, obrigatorios.txt e cta.txt
  - tipo 'manter' continua parecido (A >=60%, B >=85%); 'trocar' realmente mudou (<85%)
  - B é mais fiel ao original que a A (aviso se não for)
Saída: <nome>__A.txt, <nome>__B.txt e <nome>__AB.md (relatório) em --saida.
"""
import argparse
import difflib
import json
import re
import sys
from pathlib import Path

TIPOS = {"manter", "adaptar", "trocar"}
MIN_RAZAO, MAX_RAZAO = 1.00, 1.20
MIN_MANTER = {"A": 0.60, "B": 0.85}
REFS = Path(__file__).resolve().parent.parent / "references"


def norm(t):
    return re.sub(r"\s+", " ", t).strip()


def solta(t):
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s]", " ", t.lower())).strip()


def linhas(p):
    if not p.exists():
        return []
    return [l.strip() for l in p.read_text(encoding="utf-8").splitlines() if l.strip() and not l.strip().startswith("#")]


def palavras(t):
    return len(re.findall(r"\S+", t))


def sim(a, b):
    return difflib.SequenceMatcher(None, norm(a).lower(), norm(b).lower(), autojunk=False).ratio()


def campo(b, v):
    if f"novo_{v}" in b:
        return b[f"novo_{v}"]
    return b.get("novo") if v == "A" else None


def validar_versao(v, d, blocos, orig_txt):
    erros, avisos = [], []
    novo = "\n\n".join(campo(b, v).strip() for b in blocos if campo(b, v).strip())
    co, cn = len(norm(orig_txt)), len(norm(novo))
    wo, wn = palavras(orig_txt), palavras(novo)
    rc, rw = cn / co, wn / wo
    if not (MIN_RAZAO <= rc <= MAX_RAZAO):
        erros.append(f"caracteres: {cn} vs {co} original = {rc:.0%} (exigido 100%-120%).")
    if not (MIN_RAZAO <= rw <= MAX_RAZAO):
        erros.append(f"palavras: {wn} vs {wo} original = {rw:.0%} (exigido 100%-120%).")
    for r, nome in ((rc, "caracteres"), (rw, "palavras")):
        if MIN_RAZAO <= r < 1.02 or 1.18 < r <= MAX_RAZAO:
            avisos.append(f"{nome} em {r:.0%}: perto do limite.")

    baixo = novo.lower()
    banidos = list(d.get("termos_origem", [])) + (list(d.get("termos_universo", [])) if v == "A" else [])
    for t in banidos:
        if t.strip() and re.search(r"(?<!\w)" + re.escape(t.lower()) + r"(?!\w)", baixo):
            erros.append(f"termo do original vazou no novo: '{t}'")
    for t in linhas(REFS / "proibicoes.txt"):
        pat = t[3:] if t.startswith("re:") else r"(?<!\w)" + re.escape(t.lower()) + r"(?!\w)"
        m = re.search(pat, baixo)
        if m:
            erros.append(f"termo proibido no novo: '{m.group(0)}'")
    limpo = solta(novo)
    for t in linhas(REFS / "obrigatorios.txt"):
        if solta(t) not in limpo:
            erros.append(f"falta trecho obrigatório (mecanismo/solução da nossa oferta): '{t}'")
    ctas = linhas(REFS / "cta.txt")
    if ctas and not any(solta(c) in limpo for c in ctas):
        erros.append("CTA literal da oferta não aparece no novo (references/cta.txt).")

    for b in blocos:
        if not b["original"].strip():
            continue
        s = sim(b["original"], campo(b, v))
        tag = f"{b['id']} ({b['funcao']})"
        if b["tipo"] == "manter" and s < MIN_MANTER[v]:
            erros.append(f"{tag} 'manter' mas só {s:.0%} parecido (mín {MIN_MANTER[v]:.0%} na versão {v}).")
        if b["tipo"] == "trocar" and s >= 0.85:
            erros.append(f"{tag} 'trocar' mas {s:.0%} igual ao original. Não foi trocado.")
        if b["tipo"] != "manter" and not b.get(f"porque_{v}", b.get("porque", "")).strip():
            avisos.append(f"{tag}: sem 'porque_{v}'.")
    return novo, erros, avisos, (rc, rw, wo, wn)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("json")
    ap.add_argument("--original", required=True)
    ap.add_argument("--saida")
    ap.add_argument("--forcar", action="store_true")
    a = ap.parse_args()

    jp = Path(a.json)
    d = json.loads(jp.read_text(encoding="utf-8"))
    orig_txt = Path(a.original).read_text(encoding="utf-8")
    saida = Path(a.saida) if a.saida else jp.parent
    saida.mkdir(parents=True, exist_ok=True)
    blocos = d.get("blocos", [])
    geral = []
    if not blocos:
        geral.append("JSON sem blocos.")
    for b in blocos:
        for k in ("id", "funcao", "tipo", "original"):
            if k not in b:
                geral.append(f"bloco {b.get('id', '?')}: falta campo '{k}'")
        if b.get("tipo") not in TIPOS:
            geral.append(f"bloco {b.get('id', '?')}: tipo deve ser {sorted(TIPOS)}")
        if campo(b, "A") is None:
            geral.append(f"bloco {b.get('id', '?')}: falta novo_A")
    versoes = ["A"] + (["B"] if blocos and all("novo_B" in b for b in blocos) else [])
    if "B" not in versoes and any("novo_B" in b for b in blocos):
        geral.append("novo_B existe em alguns blocos e não em todos.")
    if "B" not in versoes:
        print("AVISO: sem versão B. A skill deve entregar sempre A e B.")
    if not geral:
        fid = sim("\n".join(b["original"] for b in blocos), orig_txt)
        if fid < 0.97:
            geral.append(f"blocos[].original cobrem só {fid:.0%} do criativo (mín 97%). Copie o texto LITERAL.")
    total = len(geral)
    for e in geral:
        print("ERRO:", e)
    if geral:  # erro estrutural: nem --forcar segue
        sys.exit(1)

    res = {}
    for v in versoes:
        novo, erros, avisos, met = validar_versao(v, d, blocos, orig_txt)
        res[v] = (novo, erros, avisos, met)
        for e in erros:
            print(f"ERRO [{v}]:", e)
        for w in avisos:
            print(f"AVISO [{v}]:", w)
        total += len(erros)
    if "B" in res:
        sa, sb = sim(orig_txt, res["A"][0]), sim(orig_txt, res["B"][0])
        if sb < sa:
            print(f"AVISO: B ({sb:.0%}) menos fiel ao original que a A ({sa:.0%}). B deve ser a mais fiel.")
    if total and not a.forcar:
        print(f"\n{total} erro(s). Corrija o JSON e rode de novo.")
        sys.exit(1)

    base = jp.stem.replace("__ab", "").replace("__adaptado", "")
    saidas = []
    for v in versoes:
        p = saida / f"{base}__{v}.txt"
        p.write_text(res[v][0] + "\n", encoding="utf-8")
        saidas.append(str(p))
    rel = [f"# Relatório: {d.get('meta', {}).get('criativo', base)}", ""]
    dg = d.get("diagnostico", {})
    nicho = dg.get("nicho", {})
    if nicho:
        rel.append(f"- **nicho de origem:** {nicho.get('origem', '-')} ({nicho.get('classificacao', '-')})")
        rel.append(f"- **ponte da dor:** {nicho.get('ponte_dor', '-')}")
        rel.append(f"- **ponte do desejo:** {nicho.get('ponte_desejo', '-')}")
    for k in ("fatia", "dor", "desejo", "historia", "formato"):
        if dg.get(k):
            rel.append(f"- **{k}:** {dg[k]}")
    rel.append("")
    for v in versoes:
        rc, rw, wo, wn = res[v][3]
        rel.append(f"**Versão {v}:** {rc:.0%} dos caracteres, {rw:.0%} das palavras ({wn} vs {wo}).")
    rel += ["", "| Bloco | Função | Tipo | " + " | ".join(f"{v}: o que mudou" for v in versoes) + " |",
            "|---|---|---|" + "---|" * len(versoes)]
    for b in blocos:
        cells = [b.get(f"porque_{v}", b.get("porque", "")).replace("|", "/") or "-" for v in versoes]
        rel.append(f"| {b['id']} | {b['funcao']} | {b['tipo']} | " + " | ".join(cells) + " |")
    mdp = saida / f"{base}__AB.md"
    mdp.write_text("\n".join(rel) + "\n", encoding="utf-8")
    print("OK:", " | ".join(saidas + [str(mdp)]))
    if total:
        print("(gerado com --forcar apesar dos erros)")


if __name__ == "__main__":
    main()
