# -*- coding: utf-8 -*-
"""Acha a gêmea pública de um vídeo de membro, quando ela existe.

    python conferir_duplicata.py ID_DA_PLAYLIST_DE_MEMBROS "Nome do canal público"
    python conferir_duplicata.py PLaBYW76inbX7ohi5Dz_U5d8inHnC8jsSS "Kings and Generals"

Parte da biblioteca de membros é **acesso antecipado**: o mesmo conteúdo sai
público semanas ou meses depois, com outro `video_id`. O dedup do projeto é por
`video_id` e não vê isso. Em 28/11/2026 eu havia concluído que também não dava
para ver por título, porque o público reescreve — `Eastern Front #0.2 Soviet
Military in the 1920s` virou `Rise of the Red Army`, e um casamento por
similaridade de 85% achou zero pares.

**Isso estava parcialmente errado, e o lote 257 mostrou por quê.** O público
muitas vezes MANTÉM o título do episódio de membro e só acrescenta um sufixo:

    membro   Eastern Front #5: Red Army on the Run
    público  Red Army on the Run - Operation Barbarossa Continues   (19 dias)

Ou reordena, mantendo o miolo:

    membro   Peloponnesian War #3 - Battle of Pylos 425 BC
    público  Battle of Pylos 425 BC - Peloponnesian War #3 History 4K  (159 dias)

Então o que funciona é casar por SUBSTRING do miolo — o título sem o rótulo de
membro e sem a numeração da série —, não por similaridade da string inteira.
Pega os que mantêm ou reordenam; continua sem pegar os que reescrevem de fato.

**É relatório, não portão: exit 0 sempre.** O humano decidiu em 29/11/2026
deixar a duplicata entrar ("deixe duplicado mesmo se tiver nos dois"), então o
uso disto é ANOTAR a gêmea na coluna `notas` da linha, não barrar o vídeo.

Miolo curto dá falso-positivo: 'The War Begins' casa com 'Caesar's Civil War:
The War Begins 49BC'. Por isso o script exige miolo de 12 caracteres e imprime
o intervalo em dias — intervalo negativo significa que o público saiu ANTES, o
que não é acesso antecipado (é remake, ou falso-positivo).
"""
import datetime
import re
import sys

import coletar
import ordenar

MIOLO_MINIMO = 12

RUIDO = re.compile(r"(?i)\s*-?\s*\b(?:youtube|patreon)?\s*member?s?\s*exclusive\b"
                   r"|\byoutube exclusive\b|\bUPDATED\b|\bDOCUMENTARY\b"
                   r"|\bmember release\b")


def miolo(titulo):
    """O título sem o rótulo de membro e sem a numeração da série."""
    t = RUIDO.sub("", titulo).strip(" -–—:·")
    t = re.sub(r"^[^:#]{0,40}?#\s*[\d.]+\s*[:\-–]\s*", "", t)
    return " ".join(t.split())


def normalizar(t):
    return " ".join(re.sub(r"[^a-z0-9 ]+", " ", t.lower()).split())


def dias_entre(a, b):
    try:
        da = datetime.date(*map(int, str(a)[:10].split("-")))
        db = datetime.date(*map(int, str(b)[:10].split("-")))
        return (db - da).days
    except Exception:
        return None


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 0
    playlist, canal_publico = argv[1], argv[2]

    coletar.CHAVE = coletar.ler_chave()
    membros, pagina = [], None
    while True:
        r = coletar.api("playlistItems", part="snippet", playlistId=playlist,
                        maxResults=50, **({"pageToken": pagina} if pagina else {}))
        membros += [(it["snippet"]["resourceId"]["videoId"],
                     it["snippet"]["title"],
                     it["snippet"]["publishedAt"][:10])
                    for it in r.get("items", [])]
        pagina = r.get("nextPageToken")
        if not pagina:
            break

    rows = ordenar.carregar()
    publicas = [(normalizar(str(r["Título"])), r) for r in rows
                if str(r["Canal"]) == canal_publico]
    if not publicas:
        print(f"nenhuma linha com Canal == {canal_publico!r} na planilha.")
        return 0

    pares, curtos = [], 0
    for vid, titulo, pub in membros:
        m = miolo(titulo)
        if len(m) < MIOLO_MINIMO:
            curtos += 1
            continue
        mn = normalizar(m)
        if not mn:
            continue
        for tn, r in publicas:
            if mn in tn:
                pares.append((pub, vid, titulo, r, dias_entre(pub, r["publicado"])))
                break

    print(f"{len(membros)} vídeos na playlist de membros · "
          f"{len(publicas)} linhas públicas de {canal_publico!r} na planilha")
    if curtos:
        print(f"{curtos} ignorados por miolo menor que {MIOLO_MINIMO} caracteres")
    print(f"\n=== candidatos a duplicata: {len(pares)}")
    print("    (intervalo negativo = o público saiu ANTES; não é acesso "
          "antecipado, é remake ou falso-positivo)\n")

    for pub, vid, titulo, r, dias in sorted(pares):
        marca = "  <<< CONFERIR: público é mais antigo" if (dias or 0) < 0 else ""
        print(f"  membro   {pub}  {vid}  {titulo[:58]}")
        print(f"  público  {r['publicado']}  {r['video_id']}  "
              f"{str(r['Título'])[:58]}")
        print(f"     lote {r['lote']} · {r['Ano']} · intervalo "
              f"{dias if dias is not None else '?'} dias{marca}\n")

    print("Confira cada par antes de anotar: miolo genérico dá falso-positivo.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
