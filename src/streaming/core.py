
"""Núcleo do ARA 575 — Streaming & Lives.

Organiza lives realizadas, pico/média de espectadores REGISTRADOS, clipes e
crescimento do canal. Nenhuma plataforma é consultada: os números são os que
o streamer anotou (fictícios na demo).
"""
REFERENCIA = "2026-12-15"


def validar(dados):
    if not isinstance(dados, dict) or "lives" not in dados:
        raise ValueError("arquivo sem lista 'lives'")
    for live in dados["lives"]:
        for campo in ("titulo", "data", "duracao_min", "pico", "media"):
            if campo not in live:
                raise ValueError(f"live sem campo '{campo}': {live.get('titulo', '?')}")
        if live["media"] > live["pico"]:
            raise ValueError(f"média maior que o pico em '{live['titulo']}'")
        if live["duracao_min"] <= 0:
            raise ValueError(f"duração inválida em '{live['titulo']}'")
    for clipe in dados.get("clipes", []):
        if clipe.get("visualizacoes", 0) < 0:
            raise ValueError(f"clipe com visualizações negativas: {clipe.get('titulo', '?')}")


def analisar(dados):
    validar(dados)
    lives = sorted(dados["lives"], key=lambda x: x["data"])
    clipes = sorted(dados.get("clipes", []),
                    key=lambda c: -c.get("visualizacoes", 0))
    minutos = sum(l["duracao_min"] for l in lives)
    # média de espectadores ponderada pela duração de cada live
    media_pond = (sum(l["media"] * l["duracao_min"] for l in lives) / minutos
                  if minutos else 0)
    pico = max((l["pico"] for l in lives), default=0)
    melhor = max(lives, key=lambda l: l["pico"], default=None)
    novos = sum(l.get("novos_seguidores", 0) for l in lives)
    inicio = dados.get("seguidores_inicio", 0)
    fim = dados.get("seguidores_fim", inicio + novos)
    crescimento = fim - inicio
    return {
        "canal": dados.get("canal", "(sem nome)"),
        "lives": lives, "total_lives": len(lives),
        "horas_ao_vivo": round(minutos / 60, 1),
        "pico": pico, "media_ponderada": round(media_pond),
        "retencao_pico_media": round(media_pond / pico, 3) if pico else 0,
        "melhor_live": melhor,
        "clipes": clipes, "total_clipes": len(clipes),
        "views_clipes": sum(c.get("visualizacoes", 0) for c in clipes),
        "seguidores_inicio": inicio, "seguidores_fim": fim,
        "crescimento": crescimento,
        "crescimento_pct": round(crescimento / inicio * 100, 1) if inicio else 0,
        "novos_por_live": round(novos / len(lives), 1) if lives else 0,
    }


def milhar(v):
    return f"{int(round(v)):,}".replace(",", ".")


def formatar(r):
    linhas = [
        f"ARA 575 · Streaming & Lives — {r['canal']}",
        f"Lives realizadas: {r['total_lives']} · {str(r['horas_ao_vivo']).replace('.', ',')}h ao vivo",
        f"Espectadores registrados: pico {milhar(r['pico'])} · média ponderada {milhar(r['media_ponderada'])}"
        f" · retenção pico→média {round(r['retencao_pico_media'] * 100)}%",
    ]
    if r["melhor_live"]:
        m = r["melhor_live"]
        linhas.append(f"Melhor live: \"{m['titulo']}\" ({m['data']}) — pico {milhar(m['pico'])}, média {milhar(m['media'])}")
    linhas.append(f"Canal: {milhar(r['seguidores_inicio'])} → {milhar(r['seguidores_fim'])} seguidores"
                  f" (+{milhar(r['crescimento'])}, {str(r['crescimento_pct']).replace('.', ',')}%)"
                  f" · média de {str(r['novos_por_live']).replace('.', ',')} novos/live")
    linhas.append(f"Clipes: {r['total_clipes']} · {milhar(r['views_clipes'])} visualizações registradas")
    for c in r["clipes"][:3]:
        linhas.append(f"  clipe: \"{c['titulo']}\" — {milhar(c.get('visualizacoes', 0))} views")
    return "\n".join(linhas)


def dados_demo():
    return {
        "canal": "NoiteSemFim (fictício)",
        "seguidores_inicio": 18400, "seguidores_fim": 21350,
        "lives": [
            {"titulo": "Zerando o chefão final", "data": "2026-11-21", "duracao_min": 210,
             "pico": 1840, "media": 1120, "novos_seguidores": 640},
            {"titulo": "Speedrun de sábado", "data": "2026-11-28", "duracao_min": 150,
             "pico": 1325, "media": 890, "novos_seguidores": 410},
            {"titulo": "Jogando com inscritos", "data": "2026-12-05", "duracao_min": 240,
             "pico": 2610, "media": 1730, "novos_seguidores": 980},
            {"titulo": "Maratona beneficente", "data": "2026-12-12", "duracao_min": 480,
             "pico": 3950, "media": 2240, "novos_seguidores": 920},
        ],
        "clipes": [
            {"titulo": "O salto impossível", "visualizacoes": 88400, "duracao_s": 32},
            {"titulo": "Chat escolheu o nome do pet", "visualizacoes": 51200, "duracao_s": 45},
            {"titulo": "Reação ao final secreto", "visualizacoes": 39750, "duracao_s": 58},
        ],
    }


def demo():
    return analisar(dados_demo())


def grafico_svg():
    """Barras pico × média por live (demo), determinístico byte a byte."""
    lives = dados_demo()["lives"]
    maximo = max(l["pico"] for l in lives)
    largura, altura = 780, 110 + len(lives) * 64
    partes = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{largura}" height="{altura}" viewBox="0 0 {largura} {altura}">',
              f'<rect width="{largura}" height="{altura}" fill="#12121a"/>',
              '<text x="24" y="38" font-family="sans-serif" font-size="19" font-weight="bold" fill="#f0f0f5">ARA 575 · Espectadores por live: pico × média (demo)</text>']
    for i, l in enumerate(lives):
        y = 84 + i * 64
        wp = round(l["pico"] / maximo * 400)
        wm = round(l["media"] / maximo * 400)
        partes.append(f'<text x="24" y="{y}" font-family="sans-serif" font-size="13" font-weight="bold" fill="#f0f0f5">{l["titulo"]} ({l["data"]})</text>')
        partes.append(f'<rect x="24" y="{y + 6}" width="{wp}" height="13" fill="#e63946"/><text x="{30 + wp}" y="{y + 17}" font-family="sans-serif" font-size="12" fill="#f0f0f5">pico {milhar(l["pico"])}</text>')
        partes.append(f'<rect x="24" y="{y + 23}" width="{wm}" height="13" fill="#7b5ea7"/><text x="{30 + wm}" y="{y + 34}" font-family="sans-serif" font-size="12" fill="#f0f0f5">média {milhar(l["media"])}</text>')
    partes.append("</svg>")
    return "\n".join(partes) + "\n"
