"""Gera o index.html a partir do cursos.json e do professor.json. Uso: python gerar_pagina.py"""
import json
import sys
from html import escape
from pathlib import Path

BASE = Path(__file__).resolve().parent

# O cursos.json não tem categoria: a classificação fica aqui, pelo número de "ordem".
CATEGORIAS = {
    "claude": ("Claude Code e programação com IA", [1, 7, 13, 16, 17, 19, 27, 34, 36, 37]),
    "agentes": ("Agentes de IA e LLMs", [2, 4, 8, 9, 10, 14, 15, 18, 20, 25, 26, 30, 32, 35, 43, 44, 48, 51, 54]),
    "automacao": ("Automação", [3, 11, 21, 22, 28, 40, 55]),
    "programacao": ("Programação e dados", [5, 6, 23, 31, 33, 38, 45, 50, 52]),
    "negocios": ("Negócios, governança e segurança", [12, 24, 29, 39, 41, 42, 46, 47, 49, 53, 56]),
}
IDIOMAS = {"es": "Em espanhol", "en": "Em inglês", "de": "Em alemão", "fr": "Em francês"}


def inteiro(numero: int) -> str:
    return f"{numero:,}".replace(",", ".")


def decimal(numero: float) -> str:
    return f"{numero:.1f}".replace(".", ",")


def cartao(curso: dict, categoria: str) -> str:
    selos = "".join(
        f'<span class="selo">{escape(texto)}</span>'
        for texto in (curso["selo"], IDIOMAS.get(curso["idioma"]))
        if texto
    )
    # Termos que a busca encontra além do título e da descrição.
    termos = escape(" ".join(curso["o_que_aprende"]))
    return f"""                <article class="curso" data-categoria="{categoria}" data-termos="{termos}">
                    <img src="{escape(curso["imagem_arquivo"])}" alt="" width="480" height="270" loading="lazy">
                    <div class="corpo">
                        <div class="selos">{selos}</div>
                        <h3>{escape(curso["titulo"])}</h3>
                        <p class="descricao">{escape(curso["descricao"])}</p>
                        <p class="numeros"><strong>★ {decimal(curso["nota"])}</strong> · {inteiro(curso["alunos"])} alunos · {decimal(curso["horas"])} h</p>
                        <a class="botao" href="{escape(curso["url"])}" target="_blank" rel="noopener">Ver na Udemy<span class="leitor">: {escape(curso["titulo"])}</span></a>
                    </div>
                </article>"""


REDES = {"linkedin": "LinkedIn", "youtube": "YouTube", "instagram": "Instagram", "site_pessoal": "Site pessoal"}


def link(url: str, texto: str) -> str:
    return f'<a href="{escape(url)}" target="_blank" rel="noopener">{texto}</a>'


def area(item: dict) -> str:
    topicos = "".join(f"<li>{escape(topico)}</li>" for topico in item["topicos"])
    return f"""                <li>
                    <h4>{escape(item["area"])}</h4>
                    <ul class="etiquetas">{topicos}</ul>
                </li>"""


def montar(dados: dict, professor: dict) -> str:
    cursos = sorted(dados["cursos"], key=lambda c: c["ordem"])

    categoria_de = {ordem: chave for chave, (_, ordens) in CATEGORIAS.items() for ordem in ordens}
    sem_categoria = [f'{c["ordem"]} {c["titulo"]}' for c in cursos if c["ordem"] not in categoria_de]
    if sem_categoria:
        raise SystemExit("Cursos sem categoria em CATEGORIAS: " + "; ".join(sem_categoria))

    filtros = [f'<button type="button" data-filtro="todos" aria-pressed="true">Todos ({len(cursos)})</button>']
    for chave, (nome, _) in CATEGORIAS.items():
        total = sum(categoria_de[c["ordem"]] == chave for c in cursos)
        filtros.append(f'<button type="button" data-filtro="{chave}" aria-pressed="false">{nome} ({total})</button>')

    ano, mes, dia = dados["coletado_em"].split("-")
    nome = escape(professor["nome"])
    numeros = professor["estatisticas"]

    return f"""<!DOCTYPE html>
<!-- Arquivo gerado por gerar_pagina.py: não edite à mão. -->
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Cursos de {nome} | Portfólio</title>
    <meta name="description" content="{len(cursos)} cursos de Inteligência Artificial, automação e programação de {nome} na Udemy.">
    <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><rect width='32' height='32' rx='7' fill='%235b2bd1'/><text x='16' y='22' font-size='16' font-family='sans-serif' font-weight='700' text-anchor='middle' fill='white'>RM</text></svg>">
    <link rel="stylesheet" href="style.css">
    <script src="script.js" defer></script>
</head>
<body>
    <a class="pular" href="#cursos">Pular para os cursos</a>
    <nav class="menu" aria-label="Principal">
        <div class="largura">
            <a class="marca" href="#inicio">{nome}</a>
            <a href="#inicio">Início</a>
            <a href="#cursos">Cursos</a>
            <a href="#sobre">Sobre</a>
            <a href="#contato">Contato</a>
        </div>
    </nav>

    <header id="inicio">
        <div class="largura">
            <h1>Aprenda IA, automação e programação na prática</h1>
            <p>Cursos de {nome} na Udemy.</p>
            <dl class="indicadores">
                <div><dt>alunos</dt><dd>{inteiro(numeros["alunos"])}</dd></div>
                <div><dt>nota média</dt><dd>{decimal(numeros["nota"])}</dd></div>
                <div><dt>avaliações</dt><dd>{inteiro(numeros["avaliacoes"])}</dd></div>
                <div><dt>cursos</dt><dd>{len(cursos)}</dd></div>
            </dl>
        </div>
    </header>

    <main class="largura">
        <section id="cursos">
            <h2>Cursos</h2>
            <div class="controles" hidden>
                <label class="leitor" for="busca">Buscar curso</label>
                <input id="busca" type="search" placeholder="Buscar curso…" autocomplete="off">
                <div class="filtros" role="group" aria-label="Categorias">
                    {"".join(filtros)}
                </div>
                <p class="contagem" aria-live="polite"></p>
            </div>
            <div class="grade">
{chr(10).join(cartao(c, categoria_de[c["ordem"]]) for c in cursos)}
            </div>
            <p class="vazio" hidden>Nenhum curso encontrado. Tente outro termo ou categoria.</p>
        </section>

        <section id="sobre">
            <h2>Sobre o professor</h2>
            <img class="capa" src="{escape(professor["capa_arquivo"])}" alt="" width="1440" height="487" loading="lazy">
            <div class="sobre">
                <img class="foto" src="{escape(professor["foto_arquivo"])}" alt="Foto de {nome}" width="200" height="200" loading="lazy">
                <div>
                    <h3>{nome}</h3>
                    <p class="cargo">{escape(professor["titulo_profissional"])}</p>
                    <p>{escape(professor["descricao"])}</p>
                    <ul class="etiquetas" aria-label="Habilidades em destaque">{"".join(f"<li>{escape(h)}</li>" for h in professor["habilidades_em_destaque"])}</ul>
                    <p>{link(professor["links"]["video_de_apresentacao"], "Assistir ao vídeo de apresentação")}</p>
                </div>
            </div>
            <h3 class="subtitulo">Áreas de ensino</h3>
            <ul class="areas">
{chr(10).join(area(item) for item in professor["areas_de_ensino"])}
            </ul>
        </section>

        <section id="contato">
            <h2>Contato</h2>
            <p>Quer aprender com o professor? Escolha um curso e comece pela Udemy.</p>
            <ul class="links">
                <li>{link(professor["perfil_udemy"], "Perfil na Udemy")}</li>
{chr(10).join(f"                <li>{link(professor['links'][chave], rotulo)}</li>" for chave, rotulo in REDES.items())}
            </ul>
        </section>
    </main>

    <footer>
        <p>Página de estudo, não oficial. Números coletados em {dia}/{mes}/{ano}.</p>
        <p><a href="#inicio">Voltar ao topo</a></p>
    </footer>
</body>
</html>
"""


def main() -> int:
    dados = json.loads((BASE / "cursos.json").read_text(encoding="utf-8"))
    professor = json.loads((BASE / "professor.json").read_text(encoding="utf-8"))
    (BASE / "index.html").write_text(montar(dados, professor), encoding="utf-8", newline="\n")
    imagens = [c["imagem_arquivo"] for c in dados["cursos"]] + [professor["foto_arquivo"], professor["capa_arquivo"]]
    faltando = [arquivo for arquivo in imagens if not (BASE / arquivo).exists()]
    if faltando:
        print(f"Aviso: {len(faltando)} imagens ausentes. Rode: python baixar_imagens.py", file=sys.stderr)
    print(f"index.html gerado com {len(dados['cursos'])} cursos.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
