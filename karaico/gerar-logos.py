#!/usr/bin/env python3
"""Karaicó: gera o logo.svg de cada tema (o nome "Karaicó" no lugar do "Performous" na tela inicial).

As letras viram contornos (path), para não depender da fonte estar instalada no PC.
Fontes usadas (só para desenhar os contornos; licenças livres, SIL OFL):
  default             Noto Serif Bold Italic, azul-claro com brilho (como o logo original)
  dark-green          New Rocker (data/fonts), verde com borda preta e brilho
  performous+ (...)   Comfortaa Bold, branco com sombra
uso: python3 karaico/gerar-logos.py   (precisa do fontTools)
"""
import os
import sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.transformPen import TransformPen

TEXTO = "Karaicó"
W, H = 360, 85
FONTE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
TEMAS = os.path.join(FONTE, "data", "themes")


def achar(*nomes):
    for n in nomes:
        if os.path.exists(n):
            return n
    sys.exit(f"fonte não encontrada: {nomes}")


def fonte(caminho, peso=None):
    f = TTFont(caminho)
    if peso and "fvar" in f:
        from fontTools.varLib.instancer import instantiateVariableFont
        f = instantiateVariableFont(f, {"wght": peso})
    return f


def contorno(f, texto, altura, margem):
    """path SVG do texto, ajustado para caber em W x H (com margem)."""
    gs = f.getGlyphSet()
    cmap = f.getBestCmap()
    nomes = [cmap[ord(c)] for c in texto]
    # mede
    x = 0
    caixas = []
    for n in nomes:
        bp = BoundsPen(gs)
        gs[n].draw(TransformPen(bp, (1, 0, 0, 1, x, 0)))
        if bp.bounds:
            caixas.append(bp.bounds)
        x += gs[n].width
    x0 = min(b[0] for b in caixas); x1 = max(b[2] for b in caixas)
    y0 = min(b[1] for b in caixas); y1 = max(b[3] for b in caixas)
    esc = min((W - 2 * margem) / (x1 - x0), (altura - 2 * margem) / (y1 - y0))
    dx = (W - (x1 - x0) * esc) / 2 - x0 * esc
    dy = (H + (y1 - y0) * esc) / 2 + y0 * esc  # y para baixo no SVG
    pen = SVGPathPen(gs)
    x = 0
    for n in nomes:
        gs[n].draw(TransformPen(pen, (esc, 0, 0, -esc, dx + x * esc, dy)))
        x += gs[n].width
    return pen.getCommands()


def svg(corpo, filtros=""):
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<!-- Karaicó: logo gerado por karaico/gerar-logos.py (derivado do Performous, GPL v3+) -->\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">\n'
            f'  <title>Karaicó</title>\n  <defs>{filtros}</defs>\n{corpo}</svg>\n')


def brilho(id_, desvio):
    return (f'<filter id="{id_}" x="-0.1" y="-0.4" width="1.2" height="1.8">'
            f'<feGaussianBlur stdDeviation="{desvio}"/></filter>')


def main():
    serif = fonte(achar("/usr/share/fonts/noto/NotoSerif-BoldItalic.ttf",
                        "/usr/share/fonts/truetype/noto/NotoSerif-BoldItalic.ttf",
                        "/usr/share/fonts/TTF/DejaVuSerif-BoldItalic.ttf"))
    rocker = fonte(os.path.join(FONTE, "data", "fonts", "NewRocker-Regular.otf"))
    redonda = fonte(achar(os.path.expanduser("~/.local/share/fonts/Comfortaa.ttf"),
                          "/usr/share/fonts/TTF/Comfortaa.ttf",
                          "/usr/share/fonts/truetype/comfortaa/Comfortaa-Bold.ttf"), peso=700)

    d = contorno(serif, TEXTO, H, 6)
    logos = {"default": svg(
        f'  <path d="{d}" fill="#ffffff" opacity="0.8" filter="url(#b)"/>\n'
        f'  <path d="{d}" fill="#c7e5ff"/>\n', brilho("b", 3.5))}

    d = contorno(rocker, TEXTO, H, 6)
    logos["dark-green"] = svg(
        f'  <path d="{d}" fill="#ffffff" opacity="0.7" filter="url(#b)"/>\n'
        f'  <path d="{d}" fill="#00ff00" stroke="#000000" stroke-width="1"/>\n', brilho("b", 3.5))

    d = contorno(redonda, TEXTO, H, 6)
    redondo = svg(
        f'  <path d="{d}" fill="#000000" opacity="0.35" transform="translate(2 3)" filter="url(#b)"/>\n'
        f'  <path d="{d}" fill="#ffffff"/>\n', brilho("b", 2))
    for tema in os.listdir(TEMAS):
        caminho = os.path.join(TEMAS, tema, "logo.svg")
        if tema in logos:
            conteudo = logos[tema]
        elif os.path.exists(caminho):
            conteudo = redondo
        else:
            continue
        with open(caminho, "w") as f:
            f.write(conteudo)
        print("gravado", caminho)


if __name__ == "__main__":
    main()
