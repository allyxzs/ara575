
import json
import os
import sys
import threading
import unittest
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from streaming import core  # noqa: E402
from streaming.server import criar_servidor  # noqa: E402


class TestNucleo(unittest.TestCase):
    def test_demo_conferida(self):
        r = core.demo()
        self.assertEqual(r["total_lives"], 4)
        self.assertEqual(r["horas_ao_vivo"], 18.0)
        self.assertEqual(r["pico"], 3950)
        # média ponderada: (1120*210+890*150+1730*240+2240*480)/1080
        self.assertEqual(r["media_ponderada"], round((1120*210 + 890*150 + 1730*240 + 2240*480) / 1080))
        self.assertEqual(r["crescimento"], 2950)
        self.assertEqual(r["crescimento_pct"], 16.0)
        self.assertEqual(r["views_clipes"], 88400 + 51200 + 39750)
        self.assertEqual(r["melhor_live"]["titulo"], "Maratona beneficente")

    def test_clipes_ordenados(self):
        self.assertEqual(core.demo()["clipes"][0]["titulo"], "O salto impossível")

    def test_media_maior_que_pico_e_erro(self):
        with self.assertRaises(ValueError):
            core.analisar({"lives": [{"titulo": "x", "data": "2026-01-01",
                                      "duracao_min": 60, "pico": 10, "media": 11}]})

    def test_sem_lives_nao_divide_por_zero(self):
        r = core.analisar({"canal": "vazio", "lives": []})
        self.assertEqual(r["pico"], 0)
        self.assertEqual(r["media_ponderada"], 0)

    def test_demo_e_grafico_deterministicos(self):
        self.assertEqual(core.formatar(core.demo()), core.formatar(core.demo()))
        self.assertEqual(core.grafico_svg(), core.grafico_svg())
        self.assertIn("3.950", core.grafico_svg())


class TestServidor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.servidor = criar_servidor(porta=0)
        cls.base = f"http://127.0.0.1:{cls.servidor.server_address[1]}"
        cls.thread = threading.Thread(target=cls.servidor.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.servidor.shutdown()

    def test_health_demo_e_pagina(self):
        with urllib.request.urlopen(self.base + "/api/health") as resp:
            self.assertEqual(json.load(resp), {"ok": True, "agente": "ara575", "porta": 5750})
        with urllib.request.urlopen(self.base + "/api/demo") as resp:
            self.assertEqual(json.load(resp)["total_lives"], 4)
        with urllib.request.urlopen(self.base + "/") as resp:
            pagina = resp.read().decode("utf-8")
        self.assertIn("AO VIVO", pagina)
        self.assertIn("CHAT DA LIVE", pagina)

    def test_post_analisar_e_erro(self):
        req = urllib.request.Request(self.base + "/api/analisar", method="POST",
                                     data=json.dumps({"lives": []}).encode())
        with urllib.request.urlopen(req) as resp:
            self.assertEqual(json.load(resp)["total_lives"], 0)
        req = urllib.request.Request(self.base + "/api/analisar", method="POST", data=b"{ops")
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            urllib.request.urlopen(req)
        self.assertEqual(ctx.exception.code, 400)


if __name__ == "__main__":
    unittest.main()
