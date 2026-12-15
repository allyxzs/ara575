.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara575 demo
grafico:
	./bin/ara575 grafico assets/grafico.svg
serve:
	./bin/ara575 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara575 demo > /dev/null
	./bin/ara575 grafico /tmp/grafico-575.svg
	diff assets/grafico.svg /tmp/grafico-575.svg
	./bin/ara575 analisar exemplo/canal.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
