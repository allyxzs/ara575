
"""CLI do ARA 575."""
import json
import sys

from . import __version__, core

USO = """ARA 575 — Streaming & Lives (local e privado)
Uso:
  ara575 demo                          demonstração determinística offline
  ara575 analisar arquivo.json         lives/clipes/crescimento (exemplo/canal.json)
  ara575 grafico [arquivo.svg]         gráfico SVG (stdout se omitido)
  ara575 serve                         tela de transmissão em http://127.0.0.1:5750
  ara575 --version | --help"""


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    cmd = args[0] if args else ""
    try:
        if cmd == "demo":
            print(core.formatar(core.demo()))
            print("(dados fictícios de demonstração; referência 2026-12-15)")
        elif cmd == "analisar" and len(args) > 1:
            with open(args[1], encoding="utf-8") as f:
                print(core.formatar(core.analisar(json.load(f))))
        elif cmd == "grafico":
            svg = core.grafico_svg()
            if len(args) > 1:
                with open(args[1], "w", encoding="utf-8") as f:
                    f.write(svg)
            else:
                sys.stdout.write(svg)
        elif cmd == "serve":
            from .server import servir
            servir()
        elif cmd in ("--version", "-v"):
            print(f"ara575 {__version__}")
        else:
            print(USO)
            return 0 if cmd in ("", "--help", "-h") else 2
    except (OSError, ValueError) as exc:
        print(f"Erro: {exc}", file=sys.stderr)
        return 1
    return 0
