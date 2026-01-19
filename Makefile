.PHONY: install convert run clean

install:
	uv sync

convert:
	uv run python convert_model.py

run:
	uv run python run_model.py

clean:
	rm -rf Devstral-Small-2-24B-Instruct-2512-mlx .venv __pycache__ .ruff_cache
