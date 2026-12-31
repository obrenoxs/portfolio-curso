"""Confere cursos.json, categorias, capas e página. Não altera arquivos.

Uso: python .claude/skills/atualizar-cursos/scripts/verificar.py [--final]
--final também exige as capas no disco e os links no index.html.
"""
import json
import sys
from collections import Counter
from html import escape
from pathlib import Path

sys.dont_write_bytecode = True
BASE = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(BASE))
from gerar_pagina import CATEGORIAS  # noqa: E402

# Campos que gerar_pagina.py e baixar_imagens.py leem, com o tipo esperado.
CAMPOS = {
    "ordem": int, "titulo": str, "slug": str, "url": str, "descricao": str,
    "nota": (int, float), "alunos": int, "horas": (int, float), "idioma": str,
    "selo": (str, type(None)), "o_que_aprende": list, "imagem_url": str, "imagem_arquivo": str,
}


def main() -> int:
    final = "--final" in sys.argv[1:]
    dados = json.loads((BASE / "cursos.json").read_text(encoding="utf-8"))
    professor = json.loads((BASE / "professor.json").read_text(encoding="utf-8"))
    cursos = dados["cursos"]
    erros = []

    for posicao, curso in enumerate(cursos, 1):
        nome = curso.get("titulo") or f"entrada {posicao}"
        for campo, tipo in CAMPOS.items():
            if campo not in curso:
                erros.append(f"{nome}: falta o campo '{campo}'")
            elif not isinstance(curso[campo], tipo):
                erros.append(f"{nome}: '{campo}' com tipo inválido ({curso[campo]!r})")

    for campo in ("ordem", "slug", "url", "imagem_arquivo"):
        repetidos = [v for v, n in Counter(c.get(campo) for c in cursos).items() if n > 1 and v is not None]
        erros += [f"'{campo}' repetido: {v}" for v in repetidos]

    ordens = {c.get("ordem") for c in cursos}
    mapeadas = Counter(ordem for _, lista in CATEGORIAS.values() for ordem in lista)
    erros += [f"sem categoria: {c.get('ordem')} {c.get('titulo')}" for c in cursos if c.get("ordem") not in mapeadas]
    erros += [f"ordem {o} está em mais de uma categoria" for o, n in mapeadas.items() if n > 1]
    erros += [f"CATEGORIAS cita a ordem {o}, que não existe no cursos.json" for o in mapeadas if o not in ordens]

    for rotulo, valor in (("total_cursos (cursos.json)", dados.get("total_cursos")),
                          ("estatisticas.cursos (professor.json)", professor["estatisticas"].get("cursos"))):
        if valor != len(cursos):
            erros.append(f"{rotulo} é {valor}, mas há {len(cursos)} cursos")

    if final and not erros:
        pagina = (BASE / "index.html").read_text(encoding="utf-8")
        for curso in cursos:
            if not (BASE / curso["imagem_arquivo"]).is_file():
                erros.append(f"capa ausente: {curso['imagem_arquivo']}")
            if f'href="{escape(curso["url"])}"' not in pagina:
                erros.append(f"fora do index.html: {curso['titulo']}")
        total = pagina.count('<article class="curso"')
        if total != len(cursos):
            erros.append(f"index.html tem {total} cartões para {len(cursos)} cursos")

    for erro in erros:
        print(f"- {erro}")
    print(f"{len(cursos)} cursos, {len(erros)} problema(s).")
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main())
