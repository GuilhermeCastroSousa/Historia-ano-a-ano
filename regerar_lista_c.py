# -*- coding: utf-8 -*-
"""Regenera a tabela da Lista C do vocabulario-canonico.md a partir da planilha.

A tabela vai do cabecalho `| n | Tema | Subtemas |` ate a ultima linha `| ... |`
seguida. Ordenada por numero de linhas, decrescente, e depois pelo nome do tema.
Subtemas na mesma ordem, com a contagem entre parenteses; `—` quando o tema nao
tem subtema nenhum.
"""
import collections
import re
import sys
sys.path.insert(0, r"C:\Users\guilh\Historia-ano-a-ano")
import ordenar

DOC = r"C:\Users\guilh\Historia-ano-a-ano\vocabulario-canonico.md"
CABECALHO = "| n | Tema | Subtemas |"

rows = ordenar.carregar()
por_tema = collections.Counter(str(r["Tema"]) for r in rows)
subtemas = collections.defaultdict(collections.Counter)
for r in rows:
    s = r["Subtema"]
    if s not in (None, "", "None"):
        subtemas[str(r["Tema"])][str(s)] += 1

linhas = []
for tema, n in sorted(por_tema.items(), key=lambda kv: (-kv[1], kv[0])):
    subs = subtemas.get(tema)
    if subs:
        texto = " · ".join(f"{s} ({c})" for s, c in
                           sorted(subs.items(), key=lambda kv: (-kv[1], kv[0])))
    else:
        texto = "—"
    linhas.append(f"| {n} | {tema} | {texto} |")

doc = open(DOC, encoding="utf-8").read().splitlines()
try:
    i = doc.index(CABECALHO)
except ValueError:
    print("cabecalho da tabela nao encontrado")
    sys.exit(1)

# a tabela e' o cabecalho + separador + as linhas de dado seguidas
j = i + 2
while j < len(doc) and doc[j].startswith("| "):
    j += 1

novo = doc[:i + 2] + linhas + doc[j:]
with open(DOC, "w", encoding="utf-8") as f:
    f.write("\n".join(novo) + "\n")

# Duas contagens, e elas NAO sao iguais: o doc historicamente usa a de PARES,
# porque um mesmo nome de subtema pode viver sob temas diferentes. Imprimir so
# a de nomes faz a proxima pessoa ler uma regressao que nao existe.
n_pares = sum(len(subs) for subs in subtemas.values())
n_nomes = len({s for subs in subtemas.values() for s in subs})
print(f"Lista C regerada: {len(por_tema)} temas-raiz, {len(linhas)} linhas de "
      f"tabela")
print(f"   subtemas: {n_pares} pares (tema, subtema) · {n_nomes} nomes distintos")
print(f"   o doc usa a contagem de PARES — {n_pares}")
print(f"   (substituiu {j - i - 2} linhas antigas)")
