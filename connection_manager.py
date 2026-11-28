
from datetime import datetime
from contextlib import ExitStack


class ConnectionManager:
    def __init__(self, service_name):
        self.service_name = service_name

    def __enter__(self):
        print(f"[{datetime.now()}] Connexion à {self.service_name} établie.")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print(f"[{datetime.now()}] Déconnexion de {self.service_name}.")

        if exc_type:
            print(f"Erreur détectée : {exc_type.__name__} — {exc_value}")

        return False


# Partie 1 : Connexion simple
print("--- Partie 1 ---")

with ConnectionManager("Serveur X") as conn:
    print("Travail effectué sur", conn.service_name)


# Partie 2 : ExitStack + fichier log
print("\n--- Partie 2 ---")

with ExitStack() as stack:
    log = stack.enter_context(open("log.txt", "a", encoding="utf-8"))
    conn = stack.enter_context(ConnectionManager("Serveur X"))

    log.write(f"[{datetime.now()}] Tâche effectuée sur {conn.service_name}\n")
    print("Tâche enregistrée dans log.txt")


# Partie 3 : Simulation d'erreur
print("\n--- Partie 3 ---")

try:
    with ExitStack() as stack:
        log = stack.enter_context(open("log.txt", "a", encoding="utf-8"))
        conn = stack.enter_context(ConnectionManager("Base Y"))

        log.write(f"[{datetime.now()}] Traitement sur {conn.service_name}\n")

        raise RuntimeError("Erreur de traitement")

except RuntimeError as e:
    print("Erreur récupérée :", e)
