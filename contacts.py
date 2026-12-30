import json
from pathlib import Path

FICHIER = Path("contacts.json")

def charger_contacts():
    if not FICHIER.exists():
        return []
    return json.loads(FICHIER.read_text(encoding="utf-8"))

def sauvegarder_contacts(contacts):
    FICHIER.write_text(json.dumps(contacts, indent=2, ensure_ascii=False), encoding="utf-8")

def ajouter_contact(nom, telephone, email=""):
    contacts = charger_contacts()
    contacts.append({"nom": nom, "telephone": telephone, "email": email})
    sauvegarder_contacts(contacts)

def rechercher_contact(nom):
    contacts = charger_contacts()
    return [c for c in contacts if nom.lower() in c["nom"].lower()]

def supprimer_contact(nom):
    contacts = charger_contacts()
    nouveaux = [c for c in contacts if c["nom"].lower() != nom.lower()]
    sauvegarder_contacts(nouveaux)

if __name__ == "__main__":
    ajouter_contact("Exemple", "+216 20 000 000", "exemple@mail.tn")
    print("Resultats :", rechercher_contact("Exemple"))
