"""Percorre todas as etapas de uma aula rodando, tira screenshots e aponta problemas.

Uso (precisa do app rodando):
    uv run -q --with playwright python tour.py --url http://localhost:3000 --saida /tmp/shots

Verifica, em cada etapa:
  - erros de JavaScript e de console (ignora o aviso conhecido do react-plotly);
  - se o conteúdo da etapa começa dentro da tela (bug clássico de altura do scroll_area);
  - se o título da etapa mudou (navegação funcionando);
  - quantos gráficos Plotly renderizaram.
Sai com código 1 se encontrar algum problema.
"""

from __future__ import annotations

import argparse
import asyncio
import shutil
import sys
from pathlib import Path

from playwright.async_api import async_playwright

IGNORAR = ("UNSAFE_componentWillMount", "componentDidMount", "Please update the following")


def _navegador() -> str | None:
    for nome in ("google-chrome", "chromium", "chromium-browser"):
        if caminho := shutil.which(nome):
            return caminho
    return None


async def main(url: str, saida: Path, largura: int, altura: int) -> int:
    saida.mkdir(parents=True, exist_ok=True)
    problemas: list[str] = []
    async with async_playwright() as p:
        exe = _navegador()
        b = await p.chromium.launch(executable_path=exe, headless=True) if exe else await p.chromium.launch()
        pg = await b.new_page(viewport={"width": largura, "height": altura})
        erros: list[str] = []
        pg.on("pageerror", lambda e: erros.append(f"pageerror: {str(e)[:300]}"))
        pg.on("console", lambda m: erros.append(f"console: {m.text[:300]}")
              if m.type == "error" and not any(s in m.text for s in IGNORAR) else None)

        await pg.goto(url, wait_until="networkidle")
        await pg.wait_for_selector(".ds-etapa", timeout=60_000)
        await pg.wait_for_timeout(2500)

        total = await pg.evaluate("() => { const m = document.querySelector('.ds-etapa')?.innerText.match(/ETAPA \\d+ DE (\\d+)/); return m ? +m[1] : 0 }")
        if not total:
            print("Não encontrei 'ETAPA n DE N': a página usa o layout do design system?")
            return 1

        async def esperar_graficos() -> None:
            """O Plotly carrega sob demanda (e devagar no 1º acesso ao servidor de dev):
            espera a contagem de gráficos ficar estável por ~1,5 s, até 20 s."""
            anterior, estavel = -1, 0
            for tentativa in range(40):
                await pg.wait_for_timeout(500)
                n = await pg.evaluate("document.querySelectorAll('.ds-etapa .main-svg').length")
                estavel = estavel + 1 if n == anterior else 0
                anterior = n
                # "0 gráficos" só é aceito depois de ~8 s (o Plotly pode ainda estar carregando)
                if estavel >= 3 and (n > 0 or tentativa >= 16):
                    return

        titulo_anterior = None
        for i in range(total):
            await esperar_graficos()
            info = await pg.evaluate("""() => {
                const el = document.querySelector('.ds-etapa');
                const r = el.getBoundingClientRect();
                return {topo: r.top, titulo: el.querySelector('h1,h2,h3')?.innerText || '',
                        graficos: document.querySelectorAll('.ds-etapa .main-svg').length};
            }""")
            nome = f"etapa{i + 1:02d}.png"
            await pg.screenshot(path=str(saida / nome))
            linha = f"[{i + 1:02d}/{total}] {info['titulo'][:60]:<60} gráficos={info['graficos']}"
            if info["topo"] > altura * 0.5:
                problemas.append(f"etapa {i + 1}: conteúdo começa em y={info['topo']:.0f} (fora da tela?)")
            if info["titulo"] == titulo_anterior:
                problemas.append(f"etapa {i + 1}: título não mudou, a navegação falhou?")
            titulo_anterior = info["titulo"]
            if erros:
                problemas += [f"etapa {i + 1}: {e}" for e in erros]
                erros.clear()
            print(linha)
            await pg.keyboard.press("ArrowRight")
        await b.close()

    print(f"\nScreenshots em: {saida}")
    if problemas:
        print("\nPROBLEMAS:")
        print("\n".join(f"  - {p}" for p in problemas))
        return 1
    print("Nenhum problema encontrado.")
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", default="http://localhost:3000")
    ap.add_argument("--saida", type=Path, default=Path("tour-screenshots"))
    ap.add_argument("--largura", type=int, default=1600)
    ap.add_argument("--altura", type=int, default=1000)
    a = ap.parse_args()
    sys.exit(asyncio.run(main(a.url, a.saida, a.largura, a.altura)))
