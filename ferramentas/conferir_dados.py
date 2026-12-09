#!/usr/bin/env python3
"""Preguntas Biblicas - app Android 1.1: confere, campo a campo, que ui/dados/perguntas.js e igual aos 66 JSON
de dados/preguntas-es (id, question, options, correct, lesson, na mesma ordem) e que a referencia, a pista
e o texto de cada versiculo sao os mesmos do site (dados/site/todas.js, copia do site), inclusive a
resposta certa guardada la de forma codificada. Confere tambem que o texto de cada versiculo e igual ao
VPL Reina-Valera 1909 (ortografia actualizada) em fontes/rv1909-actualizada/ (intervalo 13:8-9 = "8 <texto> 9 <texto>").
Uso (WSL, na raiz do repositorio):  python3 -B ferramentas/conferir_dados.py
Saida final: "RESULTADO: OK, iguais" ou "RESULTADO: FALHOU".
"""
import glob
import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)  # raiz deste repositorio
ES = os.path.join(RAIZ, "dados", "preguntas-es")
SITE = os.path.join(RAIZ, "dados", "site")
JS = os.path.join(RAIZ, "ui", "dados", "perguntas.js")
PREFIXO = "window.QUIZ_DADOS = "
CAMPOS = ("id", "question", "options", "correct", "lesson")
VPL = os.path.join(RAIZ, "fontes", "rv1909-actualizada", "rv1909-ortografia-actualizada_vpl.txt")


def ler_vpl():
    """{(livro 1-66, cap, vers): texto}; os livros sao numerados pela ordem em que aparecem no VPL."""
    rv, codigos = {}, []
    for ln in open(VPL, encoding="utf-8"):
        m = re.match(r"^(\S+) (\d+):(\d+) ?(.*)$", ln.rstrip("\r\n"))
        if not m:
            continue
        if not codigos or codigos[-1] != m.group(1):
            codigos.append(m.group(1))
        if m.group(4).strip():
            rv[(len(codigos), int(m.group(2)), int(m.group(3)))] = m.group(4)
    return rv, len(codigos)


def texto_vpl(rv, num, ref):
    """Texto esperado para a referencia do site ("Libro 13:8" ou "Libro 13:8-9"), igual ao site."""
    m = re.search(r" (\d+):(\d+)(?:-(\d+))?$", ref)
    if not m:
        return None
    cap, ini = int(m.group(1)), int(m.group(2))
    fim = int(m.group(3) or ini)
    if fim == ini:
        return rv.get((num, cap, ini))
    partes = []
    for v in range(ini, fim + 1):
        if rv.get((num, cap, v)) is None:
            return None
        partes.append(f"{v} {rv[(num, cap, v)]}")
    return " ".join(partes)


def certo_do_site(q):
    """Mesma conta do quiz.js do site (indiceCerto)."""
    s = sum(ord(c) for c in q["id"])
    return "ABC"[(q["c"] - (s % 3) + 3) % 3]


def main():
    linha = next(l for l in open(JS, encoding="utf-8").read().splitlines() if l.startswith(PREFIXO))
    app = json.loads(linha[len(PREFIXO):].rstrip(";"))
    meta = json.loads(re.search(r"QUIZ\.livros = (\[.*\]);", open(os.path.join(SITE, "livros.js"), encoding="utf-8").read()).group(1))
    todas = {}
    for l in open(os.path.join(SITE, "todas.js"), encoding="utf-8"):
        m = re.match(r"QUIZ\.p\[(\d+)\] = (\[.*\]);$", l.strip())
        if m:
            todas[int(m.group(1))] = {q["id"]: q for q in json.loads(m.group(2))}

    rv, n_livros_vpl = ler_vpl()
    erros = [] if n_livros_vpl == 66 else [f"VPL com {n_livros_vpl} livros"]
    iguais_vpl = 0
    arquivos = sorted(glob.glob(os.path.join(ES, "[0-9][0-9]-*.json")))
    if len(arquivos) != 66 or len(app["livros"]) != 66:
        erros.append(f"livros: json={len(arquivos)} app={len(app['livros'])}")
    total_json = campos = com_ref = 0
    for caminho, livro, m in zip(arquivos, app["livros"], meta):
        base = os.path.basename(caminho)
        if base[:6] != f"{livro['num']:02d}-{livro['sigla']}" or livro["nome"] != m["nome"] or livro["testamento"] != m["t"]:
            erros.append(f"livro: {base} x {livro['num']} {livro['sigla']} {livro['nome']}")
        originais = json.load(open(caminho, encoding="utf-8"))
        total_json += len(originais)
        if len(originais) != len(livro["perguntas"]):
            erros.append(f"{base}: {len(originais)} no JSON, {len(livro['perguntas'])} no app")
        for o, a in zip(originais, livro["perguntas"]):
            for k in CAMPOS:
                campos += 1
                if o[k] != a.get(k):
                    erros.append(f"{o['id']}: campo {k} diferente")
            extra = set(a) - set(CAMPOS) - {"verse", "text"}
            if extra:
                erros.append(f"{o['id']}: campos a mais {sorted(extra)}")
            s = todas.get(livro["num"], {}).get(o["id"])
            if not s:
                erros.append(f"{o['id']}: nao esta no site")
                continue
            campos += 3
            if a["verse"] != s["v"] or s["d"] != "Pista: lea " + s["v"]:
                erros.append(f"{o['id']}: referencia diferente do site")
            if o.get("ref"):
                com_ref += 1
                if a["verse"] != o["ref"]:
                    erros.append(f"{o['id']}: ref do JSON nao usado")
            if not a["text"] or a["text"] != s["t"]:
                erros.append(f"{o['id']}: texto do versiculo diferente do site (ou vazio)")
            if a["text"] and a["text"] == texto_vpl(rv, livro["num"], a["verse"]):
                iguais_vpl += 1
            else:
                erros.append(f"{o['id']}: texto do versiculo diferente do VPL RV1909 actualizada")
            if certo_do_site(s) != o["correct"]:
                erros.append(f"{o['id']}: resposta certa diferente do site")
    total_app = sum(len(l["perguntas"]) for l in app["livros"])
    print(f"JSON: {len(arquivos)} livros, {total_json} perguntas ({com_ref} com ref RV1909 propria)")
    print(f"App:  {len(app['livros'])} livros, {total_app} perguntas (campo total = {app['total']}), {campos} campos conferidos")
    print(f"VPL:  {iguais_vpl} versiculos iguais ao texto RV1909 (ortografia actualizada) de fontes/rv1909-actualizada/")
    if not (total_app == total_json == app["total"] == 1338):
        erros.append("totais diferentes de 1338")
    for e in erros[:30]:
        print("ERRO:", e)
    ok = not erros
    print("RESULTADO: OK, iguais" if ok else f"RESULTADO: FALHOU ({len(erros)} erros)")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
