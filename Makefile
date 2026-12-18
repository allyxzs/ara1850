.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1850 demo
grafico:
	./bin/ara1850 grafico assets/grafico.svg
serve:
	./bin/ara1850 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1850 grafico /tmp/ara1850-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1850-grafico-check.svg
	./bin/ara1850 demo > /dev/null
	./bin/ara1850 compare exemplo/trips.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
