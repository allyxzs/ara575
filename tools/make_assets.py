#!/usr/bin/env python3
"""Gera assets/print.png (820x460) e assets/demo.gif com PIL, desenhando a
UI-objeto do agente com os dados fictícios da demo. Determinístico."""
import os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 820, 460
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONO_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
def F(tam, tipo="sans"):
    cam = {"sans": SANS, "sansb": SANS_B, "serif": SERIF, "serifb": SERIF_B, "mono": MONO, "monob": MONO_B}[tipo]
    try:
        return ImageFont.truetype(cam, tam)
    except OSError:
        return ImageFont.load_default()
def txt(d, xy, s, tam=16, cor=(30,30,30), tipo="sans", anchor="la"):
    d.text(xy, s, font=F(tam, tipo), fill=cor, anchor=anchor)

def cena(t):
    img = Image.new("RGB", (W, H), (11, 11, 16)); d = ImageDraw.Draw(img)
    # tela de transmissão
    d.rounded_rectangle([35, 35, 560, 425], 12, fill=(23, 23, 34))
    d.rounded_rectangle([35, 35, 560, 330], 12, fill=(42, 32, 70))
    d.ellipse([215, 95, 380, 260], fill=(58, 42, 90))
    d.polygon([(282, 140), (282, 215), (345, 177)], fill=(240, 240, 245))
    if int(t * 8) % 2 == 0:
        d.rounded_rectangle([55, 55, 165, 88], 5, fill=(230, 57, 70))
        txt(d, (110, 71), "● AO VIVO", 15, (255,255,255), "sansb", "mm")
    esp = int(3950 * min(1, t * 1.4))
    d.rounded_rectangle([400, 55, 540, 88], 5, fill=(10, 10, 14))
    txt(d, (470, 71), f"{esp:,}".replace(",", ".") + " de pico", 14, (240,240,245), "sans", "mm")
    txt(d, (297, 292), "ARA 575 · Streaming & Lives", 21, (240,240,245), "sansb", "ma")
    txt(d, (60, 352), "NoiteSemFim · 4 lives · 18,0h ao vivo", 15, (240,240,245), "sansb")
    txt(d, (60, 380), "média ponderada 1.721 · seguidores 18.400 → 21.350 (+16,0%)", 13, (201,196,221), "sans")
    # chat ao lado
    d.rounded_rectangle([580, 35, 788, 425], 12, fill=(18, 18, 26), outline=(42,42,58), width=2)
    txt(d, (604, 58), "CHAT DA LIVE", 14, (167,159,208), "sansb")
    d.line([580, 88, 788, 88], fill=(42,42,58), width=2)
    msgs = [("mod_lua", "bem-vindos à demo!", (255,179,186)),
            ("pedro_joga", "esse canal só cresce", (143,208,255)),
            ("bia_plays", "o clipe do salto!!", (143,208,255)),
            ("mod_lua", "clipe novo no ar", (255,179,186)),
            ("rafa_dev", "pico de 3.950 hoje", (143,208,255)),
            ("luana", "maratona foi linda", (143,208,255))]
    n = max(1, int(t * 6.99))
    for i, (quem, msg, cor) in enumerate(msgs[:n]):
        y = 108 + i * 50
        txt(d, (604, y), quem + ":", 13, cor, "sansb")
        txt(d, (604, y + 20), msg, 13, (240,240,245), "sans")
    return img

def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    cena(1.0).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [cena(i / 15) for i in range(16)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=140, loop=0)
    print("assets/print.png e assets/demo.gif gerados")
if __name__ == "__main__":
    main()
