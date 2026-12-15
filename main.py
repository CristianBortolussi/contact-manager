import json

def carica_contatti():
    with open("contacts.json", "r", encoding="utf-8") as file:
        return json.load(file)


def salva_contatti():
    with open("contacts.json", "w", encoding="utf-8") as file:
        json.dump(contatti, file, indent=4)


contatti = carica_contatti()

def menu():
    print("\n===== RUBRICA CONTATTI =====")
    print("1. Inserisci contatto")
    print("2. Visualizza contatti")
    print("3. Cerca contatto")
    print("4. Modifica contatto")
    print("5. Elimina contatto")
    print("0. Esci")


def inserisci_contatto():
    nome = input("Inserisci il nome: ")
    cognome = input("Inserisci il cognome: ")
    telefono = input("Inserisci il numero di telefono: ")
    email = input("Inserisci l'email: ")

    contatto = {
        "nome": nome,
        "cognome": cognome,
        "telefono": telefono,
        "email": email
    }

    contatti.append(contatto)
    salva_contatti()
    print("Contatto inserito correttamente!")

    print("Contatto inserito correttamente!")


def visualizza_contatti():
    if len(contatti) == 0:
        print("La rubrica è vuota.")
        return

    print("\n===== ELENCO CONTATTI =====")

    for i, contatto in enumerate(contatti, start=1):
        print(f"\nContatto numero {i}")
        print(f"Nome: {contatto['nome']}")
        print(f"Cognome: {contatto['cognome']}")
        print(f"Telefono: {contatto['telefono']}")
        print(f"Email: {contatto['email']}")
        print("---------------------------")


def cerca_contatto():
    if len(contatti) == 0:
        print("La rubrica è vuota.")
        return

    ricerca = input("Inserisci il nome o il cognome da cercare: ").strip().lower()

    if ricerca == "":
        print("Inserisci un termine di ricerca valido.")
        return

    trovato = False

    for contatto in contatti:
        if ricerca in contatto["nome"].lower() or ricerca in contatto["cognome"].lower():
            print("\n===== CONTATTO TROVATO =====")
            print(f"Nome: {contatto['nome']}")
            print(f"Cognome: {contatto['cognome']}")
            print(f"Telefono: {contatto['telefono']}")
            print(f"Email: {contatto['email']}")
            print("---------------------------")

            trovato = True

    if not trovato:
        print("Nessun contatto trovato.")

def modifica_contatto():

    if len(contatti) == 0:
        print("La rubrica è vuota.")
        return

    visualizza_contatti()

    scelta = input("Numero del contatto da modificare: ")

    if not scelta.isdecimal():
        print("Numero non valido.")
        return

    indice = int(scelta) - 1

    if indice < 0 or indice >= len(contatti):
        print("Contatto inesistente.")
        return

    contatto = contatti[indice]

    print("Premi Invio per mantenere il valore attuale.")

    for campo in contatto:
        valore = input(f"{campo} [{contatto[campo]}]: ")

        if valore != "":
            contatto[campo] = valore

    salva_contatti()
    print("Contatto modificato correttamente!")

def elimina_contatto():
    if len(contatti) == 0:
        print("La rubrica è vuota.")
        return

    visualizza_contatti()

    scelta = input("Numero del contatto da eliminare: ")

    if scelta.isdecimal() and 1 <= int(scelta) <= len(contatti):
        conferma = input("Confermi l'eliminazione? (s/n): ")

        if conferma.lower() == "s":
            contatti.pop(int(scelta) - 1)
            salva_contatti()
            print("Contatto eliminato!")
        else:
            print("Eliminazione annullata.")
    else:
        print("Numero non valido.")

while True:
    menu()

    scelta = input("Seleziona un'opzione: ")

    if scelta == "1":
        inserisci_contatto()

    elif scelta == "2":
        visualizza_contatti()

    elif scelta == "3":
        cerca_contatto()

    elif scelta == "4":
        modifica_contatto()

    elif scelta == "5":
        elimina_contatto()

    elif scelta == "0":
        print("Chiusura del programma.")
        break

    else:
        print("Opzione non valida. Riprova.")
