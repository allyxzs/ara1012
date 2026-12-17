# ARA 1012 Atlas de Oceanos
.PHONY: test demo grafico serve assets check clean

test:
	python3 -m unittest discover -s tests -v

demo:
	./bin/ara1012 demo

grafico:
	./bin/ara1012 grafico assets/grafico.svg

serve:
	./bin/ara1012 serve

assets:
	python3 tools/make_assets.py

check: test
	./bin/ara1012 grafico /tmp/ara1012-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1012-grafico-check.svg
	./bin/ara1012 demo > /dev/null
	./bin/ara1012 atlas exemplo/atlas.json > /dev/null

clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
