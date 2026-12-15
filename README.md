# ARA 575 — Streaming & Lives

![Demonstração do ARA 575](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="Logo do ARA 575">

**Sua tela de transmissão local: lives realizadas, pico e média de espectadores, clipes e crescimento do canal.**

Família ARA 5xx (Agentes de Domínio). Local e privado: roda em `127.0.0.1:5750`, Python só com biblioteca padrão, zero dependências, sem CDN e sem mandar dado algum para fora da máquina. Não há integração com Twitch, YouTube ou qualquer plataforma — espectadores e seguidores são os que você registrou.

## O que faz

- **Lives realizadas** — total, horas ao vivo e a melhor live pelo pico.
- **Pico × média de espectadores** — média ponderada pela duração de cada live e retenção pico→média.
- **Clipes** — ordenados por visualizações registradas, com o total do canal.
- **Crescimento do canal** — seguidores no início/fim do período, variação percentual e média de novos por live.
- **Interface-objeto: tela de transmissão** com selo **AO VIVO** pulsante, contador de pico e o chat ao lado recebendo o registro das lives.
- **Interface web-objeto** própria (veja o print abaixo), sem esqueleto compartilhado com os outros ARA.
- **Gráfico SVG** gerado pelo próprio código (comando `grafico`), determinístico byte a byte — o `make check` confere com `diff`.

## Exemplo conferido (demo)

`./bin/ara575 demo` usa dados fictícios fixos e data de referência fixa (offline, determinística):

```text
ARA 575 · Streaming & Lives — NoiteSemFim (fictício)
Lives realizadas: 4 · 18,0h ao vivo
Espectadores registrados: pico 3.950 · média ponderada 1.721 · retenção pico→média 44%
Melhor live: "Maratona beneficente" (2026-12-12) — pico 3.950, média 2.240
Canal: 18.400 → 21.350 seguidores (+2.950, 16,0%) · média de 737,5 novos/live
Clipes: 3 · 179.350 visualizações registradas
  clipe: "O salto impossível" — 88.400 views
  clipe: "Chat escolheu o nome do pet" — 51.200 views
  clipe: "Reação ao final secreto" — 39.750 views
(dados fictícios de demonstração; referência 2026-12-15)
```

![Interface do ARA 575](assets/print.png)

![Gráfico gerado pelo próprio ARA 575](assets/grafico.svg)

## Como rodar

```bash
./bin/ara575 demo                      # demonstração determinística offline
./bin/ara575 analisar exemplo/canal.json # seu canal em JSON
./bin/ara575 grafico assets/grafico.svg  # regenera o gráfico
./bin/ara575 serve                     # http://127.0.0.1:5750
./bin/ara575 --version
```

Formato do arquivo ([`exemplo/canal.json`](exemplo/canal.json)): `canal`, `seguidores_inicio`, `seguidores_fim`, `lives[]` (`titulo`, `data`, `duracao_min`, `pico`, `media`, `novos_seguidores`) e `clipes[]` (`titulo`, `visualizacoes`, `duracao_s`). Média maior que o pico é rejeitada como erro de registro. Requer Python 3.10+.

## Interface web e API JSON

O servidor escuta **só** em `127.0.0.1:5750` (nada sai da máquina, sem CDN, sem telemetria):

- `GET /` — a interface-objeto.
- `GET /api/health` → `{"ok":true,"agente":"ara575","porta":5750}`
- `GET /api/demo` — o resumo da demonstração em JSON.
- `POST /api/analisar` — corpo JSON no formato do exemplo; devolve o resumo (400 se inválido).

## Testes

```bash
make check   # testes + demo + gráfico conferido byte a byte
```

Testes `unittest` cobrem a demo conferida à mão (média ponderada, crescimento), ordenação de clipes, validação, canal sem lives, determinismo e o servidor (health/demo/POST/página).

## Privacidade

Local e privado, no padrão da família ARA 5xx: só biblioteca padrão da linguagem, zero dependências, nenhuma chamada de rede externa, nenhum dado enviado para nuvem. Os números são os que você registra no arquivo JSON ou envia para a API local — o agente calcula e organiza, não inventa audiência, receita nem resultado.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
