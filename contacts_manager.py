# Gildanet-Projects: Simple Contacts Manager
contacts = {}

def add_contact(name, phone):
    contacts[name] = phone
    print(f"Contact ajouté : {name} -> {phone}")

def view_contacts():
    if not contacts:
        print("Aucun contact trouvé.")
    for name, phone in contacts.items():
        print(f"{name}: {phone}")

def search_contact(name):
    if name in contacts:
        print(f"{name}: {contacts[name]}")
    else:
        print(f"{name} non trouvé.")

def main():
    while True:
        print("\n--- Gildanet Contacts Manager ---")
        print("1. Ajouter un contact")
        print("2. Voir tous les contacts")
        print("3. Rechercher un contact")
        print("4. Quitter")
        choice = input("Choisissez une option (1-4): ")

        if choice == '1':
            name = input("Nom: ")
            phone = input("Numéro de téléphone: ")
            add_contact(name, phone)
        elif choice == '2':
            view_contacts()
        elif choice == '3':
            name = input("Nom à rechercher: ")
            search_contact(name)
        elif choice == '4':
            print("Au revoir !")
            break
        else:
            print("Option invalide, réessayez.")

if __name__ == "__main__":
    main()