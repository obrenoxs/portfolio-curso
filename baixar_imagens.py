"""Baixa as capas de cursos.json e as imagens de professor.json. Uso: python baixar_imagens.py"""
import json
import sys
import time
import urllib.request
from pathlib import Path

BASE = Path(__file__).resolve().parent


def baixar(url: str, destino: Path) -> None:
    pedido = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(pedido, timeout=30) as resposta:
        dados = resposta.read()
    destino.write_bytes(dados)


def main() -> int:
    cursos = json.loads((BASE / "cursos.json").read_text(encoding="utf-8"))["cursos"]
    professor = BASE / "professor.json"
    if professor.exists():
        dados = json.loads(professor.read_text(encoding="utf-8"))
        for nome in ("foto", "capa"):
            destino = BASE / dados[f"{nome}_arquivo"]
            destino.parent.mkdir(parents=True, exist_ok=True)
            try:
                baixar(dados[f"{nome}_url"], destino)
                print(f"[professor] {destino.name}")
            except OSError as erro:
                print(f"FALHOU {nome} do professor: {erro}", file=sys.stderr)
    falhas = []
    for curso in cursos:
        destino = BASE / curso["imagem_arquivo"]
        destino.parent.mkdir(parents=True, exist_ok=True)
        if destino.exists() and destino.stat().st_size > 0:
            continue  # já baixada: pode rodar de novo sem repetir
        try:
            baixar(curso["imagem_url"], destino)
            print(f"[{curso['ordem']:02d}/{len(cursos)}] {destino.name}")
            time.sleep(0.2)
        except OSError as erro:
            falhas.append((curso["ordem"], curso["titulo"], erro))
    for ordem, titulo, erro in falhas:
        print(f"FALHOU {ordem:02d} {titulo}: {erro}", file=sys.stderr)
    print(f"Concluído: {len(cursos) - len(falhas)} de {len(cursos)} imagens.")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
