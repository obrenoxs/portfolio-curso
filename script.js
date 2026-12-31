// Busca e filtro por categoria. Sem JavaScript, todos os cursos continuam visíveis.
const controles = document.querySelector(".controles");
const busca = document.querySelector("#busca");
const botoes = document.querySelectorAll(".filtros button");
const contagem = document.querySelector(".contagem");
const vazio = document.querySelector(".vazio");

// Ignora maiúsculas e acentos: "automacao" encontra "Automação".
const normalizar = (texto) => texto.normalize("NFD").replace(/\p{Diacritic}/gu, "").toLowerCase();

const cursos = [...document.querySelectorAll(".curso")].map((elemento) => ({
    elemento,
    categoria: elemento.dataset.categoria,
    texto: normalizar([
        elemento.querySelector("h3").textContent,
        elemento.querySelector(".descricao").textContent,
        elemento.dataset.termos,
    ].join(" ")),
}));

let filtro = "todos";

function atualizar() {
    const palavras = normalizar(busca.value).split(/\s+/).filter(Boolean);
    let visiveis = 0;

    for (const curso of cursos) {
        const mostrar = (filtro === "todos" || curso.categoria === filtro)
            && palavras.every((palavra) => curso.texto.includes(palavra));
        curso.elemento.hidden = !mostrar;
        if (mostrar) visiveis += 1;
    }

    contagem.textContent = `${visiveis} ${visiveis === 1 ? "curso" : "cursos"}`;
    vazio.hidden = visiveis > 0;
}

for (const botao of botoes) {
    botao.addEventListener("click", () => {
        filtro = botao.dataset.filtro;
        botoes.forEach((outro) => outro.setAttribute("aria-pressed", String(outro === botao)));
        atualizar();
    });
}

busca.addEventListener("input", atualizar);
controles.hidden = false;
atualizar();
