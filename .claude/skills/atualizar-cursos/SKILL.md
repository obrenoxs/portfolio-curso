---
name: atualizar-cursos
description: Propaga mudanças do cursos.json para o site do portfólio (capas, categoria, index.html e documentação). Use sempre que um curso for adicionado, alterado ou removido, quando o usuário disser "adicionei um curso", "atualiza os cursos", "o curso novo não aparece na página", ou quando pedir para incluir um curso a partir de um link ou de dados colados na conversa.
---

# Atualizar cursos

O `cursos.json` é a fonte dos dados. O `index.html` é gerado por `gerar_pagina.py`, então nunca o edite à mão. O `baixar_imagens.py` já lê o JSON: um curso novo não exige mudança no código dele, só que seja executado.

Rode os comandos na raiz do projeto.

## Passos

1. **Ache o que mudou e confira os dados.**

   ```powershell
   python .claude/skills/atualizar-cursos/scripts/verificar.py
   ```

   O script aponta campos ausentes, valores repetidos, cursos sem categoria e categorias que citam cursos que não existem mais. Se o usuário ainda não colocou o curso no JSON e só passou os dados, adicione a entrada seguindo o modelo abaixo.

2. **Não invente dados.** Nota, alunos, horas, selo e links aparecem publicamente como fatos sobre uma pessoa real. Se faltar algum valor, pergunte. Não copie de outro curso nem estime.

3. **Classifique o curso.** Em `gerar_pagina.py`, acrescente a `ordem` do curso à lista da categoria adequada em `CATEGORIAS`. Escolha pelo assunto principal do título e de `o_que_aprende`, e diga ao usuário qual escolheu. Se nenhuma servir, pergunte antes de criar uma categoria.

4. **Ajuste o total.** Atualize `total_cursos` no `cursos.json` e `estatisticas.cursos` no `professor.json`. Os outros números do professor (alunos, avaliações, nota) só mudam se o usuário informar os novos.

5. **Baixe a capa e gere a página.**

   ```powershell
   python baixar_imagens.py
   python gerar_pagina.py
   python .claude/skills/atualizar-cursos/scripts/verificar.py --final
   ```

   `--final` confirma que cada curso tem a capa no disco e o link no `index.html`. Se o download falhar, informe o erro e a URL; não troque a imagem por outra.

   O download pula capas que já existem. Se a `imagem_url` de um curso mudou, apague o arquivo antigo em `imagens/` antes.

6. **Atualize o `PLANEJAMENTO.md`:** total de cursos e tabela por categoria.

7. **Relate** quais cursos entraram, mudaram ou saíram, em que categoria ficaram e o que não pôde ser feito.

## Modelo de entrada no cursos.json

A `ordem` define a posição na página. Para um curso novo, use a maior existente mais 1, sem renumerar os outros: `CATEGORIAS` se refere aos cursos por esse número.

```json
{
  "ordem": 57,
  "titulo": "Título exato do curso",
  "slug": "trecho-final-da-url",
  "url": "https://www.udemy.com/course/trecho-final-da-url/",
  "descricao": "Uma frase curta.",
  "nota": 4.5,
  "alunos": 100,
  "horas": 3.5,
  "idioma": "pt",
  "selo": null,
  "o_que_aprende": ["Tópico que a busca deve encontrar"],
  "imagem_url": "https://img-c.udemycdn.com/course/480x270/....jpg",
  "imagem_arquivo": "imagens/57-trecho-final-da-url.jpg"
}
```

`selo` é `null` quando o curso não tem selo na Udemy. Os demais campos das entradas existentes (`avaliacoes`, `aulas`, `nivel` etc.) não aparecem na página; preencha-os quando o usuário os fornecer.

## Remoção

Apague a entrada do JSON, tire a `ordem` de `CATEGORIAS` e siga os passos 4 a 7. Pergunte antes de apagar a capa em `imagens/`.
