
from pathlib import Path


class TempFileWriter:
    def __enter__(self):
        self.filepath = Path("temp.txt")
        self.f = self.filepath.open("w", encoding="utf-8")
        return self.f

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.f.close()
        self.filepath.unlink()


with TempFileWriter() as f:
    f.write("Contenu temporaire\n")

print("Fichier temporaire supprimé.")
