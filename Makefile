.PHONY: help convert serve dev

PORT ?= 8080

help:
	@echo "  make convert   Convert all part N.csv -> docs/data/partN.json"
	@echo "  make serve     Serve docs/ at http://localhost:$(PORT)"
	@echo "  make dev       convert + serve"

convert:
	python scripts/csv_to_json.py

serve:
	python -m http.server $(PORT) --directory docs

dev: convert serve
