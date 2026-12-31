# Planejamento do portfólio — Cursos de Rodrigo Macedo

## 1. Objetivo e público

> Proposta inicial, **a confirmar**.

- **Objetivo:** apresentar em um só lugar os cursos do professor Rodrigo Macedo na Udemy.
- **Público:** quem quer encontrar e escolher um curso.
- **Natureza:** projeto de estudo, não oficial.

## 2. Situação atual

| Arquivo | O que tem |
|---|---|
| `cursos.json` | Dados dos 56 cursos (coletados em 31/12/2026) |
| `professor.json` | Perfil, áreas de ensino, números e redes do professor |
| `gerar_pagina.py` | Gera o `index.html` e define as categorias |
| `index.html` | Página gerada: menu, destaque, Cursos, Sobre o professor, Contato e rodapé |
| `style.css` | Visual (layout A, catálogo claro), com ajuste para celular |
| `script.js` | Busca e filtro por categoria |
| `imagens/` | Capas dos 56 cursos, foto e capa do professor |

| Categoria | Cursos |
|---|---|
| Claude Code e programação com IA | 10 |
| Agentes de IA e LLMs | 19 |
| Automação | 7 |
| Programação e dados | 9 |
| Negócios, governança e segurança | 11 |

**Pendências:**
- A divisão por categoria é uma proposta, **a confirmar**.
- Os dados dos arquivos JSON não foram conferidos na Udemy, e os links externos não foram abertos.

## 3. Dados necessários

| Dado | Onde entra | Situação |
|---|---|---|
| Foto | Sobre o professor | Na página |
| Biografia | Sobre o professor | Na página |
| Perfil na Udemy | Contato | Na página |
| LinkedIn e outras redes | Contato | Na página |
| Lista oficial de cursos (título, link, categoria, descrição) | Cursos | Na página, falta conferir |
| Capa de cada curso | Cartões | Na página |
| Nota e número de alunos | Cartões | Na página |
| Depoimentos | Seção nova | Opcional |
| Autorização para usar nome, foto e capas | Antes de publicar | Só se for publicar |

Nota, número de alunos e depoimentos só entram se forem reais.

## 4. Roteiro

### Fase 0 — Estrutura (concluída)
- [x] Página básica
- [x] Seções melhoradas, 28 cursos por categoria e CSS separado

### Fase 1 — Dados reais
- [x] Preencher foto, biografia e links
- [ ] Conferir títulos, links e categorias dos cursos

**Pronto quando:** não houver "a preencher" na página e cada link abrir o curso certo.

### Fase 2 — Visual
- [x] Definir cores e fontes (layout A)
- [x] Colocar capas nos cartões
- [ ] Conferir a página inteira no celular e no computador (conferidos só alguns trechos)

**Pronto quando:** o visual estiver aprovado nas duas larguras.

### Fase 3 — Funcionalidades (opcional)
- [x] Busca de cursos
- [x] Filtro por categoria

**Pronto quando:** busca e filtro mostrarem os cursos certos.

### Fase 4 — Qualidade
- [ ] Revisar acessibilidade (contraste, teclado, textos alternativos)
- [x] Título e descrição para buscadores, e ícone da aba
- [ ] Validar o HTML

**Pronto quando:** o validador não apontar erros e a página puder ser usada só com o teclado.

### Fase 5 — Publicação (opcional)
- [x] Criar o repositório Git
- [x] Publicar no GitHub Pages: https://obrenoxs.github.io/portfolio-curso/

**Pronto quando:** a página abrir pelo endereço público.

## 5. Decisões em aberto

- Página única ou várias?
- Quantos cursos em destaque?

## 6. Como trabalhar

1. Coloque os dados em uma pasta `dados/` no projeto, ou cole na conversa.
2. Avançamos uma fase por vez.
3. Ao fim de cada fase, este documento é atualizado.
