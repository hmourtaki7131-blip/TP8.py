
from contextlib import ExitStack

paths = ["a.txt", "b.txt", "c.txt"]

with ExitStack() as stack:
    files = [
        stack.enter_context(open(p, "w", encoding="utf-8"))
        for p in paths
    ]

    for f in files:
        f.write("test\n")

print("Les 3 fichiers ont été écrits et fermés.")
