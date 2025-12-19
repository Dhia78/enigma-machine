import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.cli import EnigmaCLI

if __name__ == "__main__":
    cli = EnigmaCLI()
    cli.run()
