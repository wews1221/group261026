# group261026
uv init project
uv sync
uv run python main.py

uv add pytest
uv run -m pytest . 

uv run -m pytest . -v -s

uv add pwdlib[argon2]

uv add pyjwt

uv add python-dotenv

uv add redis