
from pathlib import Path
from contextlib import contextmanager


@contextmanager
def temp_file():
    path = Path("temp.txt")
    f = path.open("w", encoding="utf-8")

    try:
        yield f
    finally:
        f.close()
        path.unlink()


with temp_file() as f:
    f.write("Autre test\n")

print("Fichier temporaire supprimé.")
