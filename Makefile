run:
	uv run fastapi dev

gen:
	uvx clientele scaffold-api -u http://127.0.0.1:8000/openapi.json -o clients/example_1 --asyncio --regen