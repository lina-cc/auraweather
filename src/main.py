import sys

# Configurar UTF-8 para emojis en consola de Windows
if sys.stdout and getattr(sys.stdout, "encoding", "").lower() != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8")

from src.cli.commands import app

if __name__ == "__main__":
    app()
