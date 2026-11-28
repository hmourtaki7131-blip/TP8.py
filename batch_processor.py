import csv
from datetime import datetime


class BatchProcessor:

    def __init__(self, fichier_csv):
        self.fichier_csv = fichier_csv
        self.fichier = None
        self.journal = None

    def __enter__(self):
        try:
            self.fichier = open(self.fichier_csv, "r", encoding="utf-8")
            self.journal = open("journal.log", "a", encoding="utf-8")

            self.journal.write(
                f"\n[{datetime.now()}] Debut du traitement.\n"
            )

            return self

        except OSError as e:
            print("Erreur d'ouverture :", e)

            if self.fichier:
                self.fichier.close()

            if self.journal:
                self.journal.close()

            raise

    def traiter(self):
        try:
            lecteur = csv.reader(self.fichier)

            # Ignorer l'en-tête
            next(lecteur, None)

            for ligne in lecteur:
                if ligne:
                    operation = ligne[0]

                    print("Traitement :", operation)

                    self.journal.write(
                        f"[{datetime.now()}] Operation : {operation}\n"
                    )

        except (OSError, csv.Error) as e:
            print("Erreur de traitement :", e)
            raise

    def __exit__(self, exc_type, exc_value, traceback):

        try:
            if self.journal:
                if exc_type:
                    self.journal.write(
                        f"[{datetime.now()}] Traitement interrompu : {exc_value}\n"
                    )
                else:
                    self.journal.write(
                        f"[{datetime.now()}] Fin du traitement.\n"
                    )

                self.journal.close()

        except OSError as e:
            print("Erreur d'ecriture dans le journal :", e)

        finally:
            if self.fichier:
                self.fichier.close()

            print("Fermeture des fichiers.")

        return False


# Programme principal
try:
    with BatchProcessor("operations.csv") as batch:
        batch.traiter()

except OSError as e:
    print("Erreur :", e)

except Exception as e:
    print("Erreur inattendue :", e)