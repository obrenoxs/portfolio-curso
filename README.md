# Portfólio de cursos · Rodrigo Macedo

Página única que reúne os 56 cursos do professor Rodrigo Macedo na Udemy, com busca e filtro por categoria. Projeto desenvolvido no curso [Formação Claude Code 2027: Domine o Ecossistema Claude](https://www.udemy.com/course/formacao-desenvolvedor-ia-com-agentes-claude-code-e-codex/).

**[Ver o site no ar](https://obrenoxs.github.io/portfolio-curso/)**

> Projeto de estudo, **não oficial**.

![Topo da página, com os números do professor e o início do catálogo](docs/inicio.png)

## Funcionalidades

- Catálogo com capa, descrição, nota, alunos, carga horária e link de cada curso
- Busca por título, descrição e conteúdo do curso, sem diferenciar acentos ou maiúsculas
- Filtro por categoria, combinável com a busca
- Seção sobre o professor, com áreas de ensino e redes sociais
- Layout adaptado para computador e celular

| Catálogo filtrado | Sobre o professor |
|---|---|
| ![Cursos filtrados por categoria](docs/cursos.png) | ![Seção sobre o professor](docs/sobre.png) |

<img src="docs/celular.png" alt="Página no celular" width="260">

## Dados

Coletados em 31/12/2026. O site não se atualiza sozinho.

| Alunos | Nota média | Avaliações | Cursos |
|---|---|---|---|
| 82.101 | 4,6 | 14.869 | 56 |

| Categoria | Cursos |
|---|---|
| Claude Code e programação com IA | 10 |
| Agentes de IA e LLMs | 19 |
| Automação | 7 |
| Programação e dados | 9 |
| Negócios, governança e segurança | 11 |

A divisão em categorias foi feita neste projeto e não vem da Udemy.

## Tecnologias

- HTML, CSS e JavaScript, sem frameworks nem dependências
- Python (somente a biblioteca padrão) para gerar a página e baixar as imagens
- GitHub Pages para a publicação

Construído com o [Claude Code](https://claude.com/claude-code). Os layouts foram comparados e a página foi testada com o Playwright.

## Como executar

```bash
git clone https://github.com/obrenoxs/portfolio-curso.git
cd portfolio-curso
```

Abra o `index.html` no navegador. Não é preciso servidor nem instalação.

## Como atualizar os cursos

O `index.html` é gerado a partir dos arquivos JSON. **Não o edite à mão.**

1. Adicione ou altere o curso no `cursos.json`.
2. Inclua o número `ordem` do curso em uma categoria, em `CATEGORIAS` no `gerar_pagina.py`.
3. Atualize o total em `cursos.json` (`total_cursos`) e em `professor.json` (`estatisticas.cursos`).
4. Gere a página:

```bash
python baixar_imagens.py
python gerar_pagina.py
python .claude/skills/atualizar-cursos/scripts/verificar.py --final
```

No Claude Code, a skill `/atualizar-cursos` conduz esses passos.

## Estrutura

| Caminho | Conteúdo |
|---|---|
| `cursos.json` | Dados dos cursos |
| `professor.json` | Perfil, números e redes do professor |
| `gerar_pagina.py` | Modelo HTML e categorias; gera o `index.html` |
| `baixar_imagens.py` | Baixa as capas e as imagens do professor |
| `index.html`, `style.css`, `script.js` | O site |
| `imagens/` | Capas, foto e banner |
| `layouts/` | As três propostas de design; a escolhida foi a A, catálogo claro |
| `docs/` | Capturas usadas neste README |
| `.claude/skills/` | Skill `atualizar-cursos` |
| `PLANEJAMENTO.md` | Fases do projeto e pendências |

## Etapas do desenvolvimento

1. Planejamento em fases
2. Três propostas de layout e escolha de uma delas
3. Geração da página a partir dos dados, com busca e filtros
4. Inclusão do perfil do professor
5. Criação da skill de atualização
6. Versionamento e publicação no GitHub Pages

## Créditos e direitos

Nome, fotos, capas e textos dos cursos pertencem aos respectivos autores e à Udemy, e aparecem aqui para fins de estudo. O curso em que o projeto foi desenvolvido é de Rodrigo Macedo e Paulo Andrade.
