
expenses = []
def show_expenses():
    if not expenses:
        print("Aucune dépense enregistrée.")
        return
    for number, expense in enumerate(expenses, start=1):
        print(f"{number}. {expense['description']} - {expense['amount']:.2f}")

def show_total():
    total = sum(item['amount'] for item in expenses)
    print(f"Total : {total:.2f}")

def show_average():
    if not expenses:
        print("Aucune dépense enregistrée.")
        return
    average = sum(item['amount'] for item in expenses) / len(expenses)
    print(f"Moyenne : {average:.2f}")

def delete_expense():
    if not expenses:
        print("Aucune dépense à supprimer.")
        return
    show_expenses()
    try:
        number = int(input("Numéro de la dépense à supprimer : "))
    except ValueError:
        print("Numéro invalide.")
        return
    if number < 1 or number > len(expenses):
        print("Numéro invalide.")
        return
    removed = expenses.pop(number - 1)
    print(f"Dépense supprimée : {removed['description']}")

def add_expense():
    description = input("Description de la dépense : ")
    amount = float(input("Montant de la dépense : "))
    expenses.append({"description": description, "amount": amount})

def main():
    while True:
        print("\n===== smart personnal expense tracker ======")
        print("1. Ajouter une dépense")
        print("2. Afficher les dépenses")
        print("3. Afficher le total")
        print("4. Calculer la moyenne")
        print("5. Supprimer une dépense")
        print("6. Quitter")

        choice = input("Votre choix : ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            show_expenses()
        elif choice == "3":
            show_total()
        elif choice == "4":
            show_average()
        elif choice == "5":
            delete_expense()
        elif choice == "6":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")

if __name__ == "__main__":
    main()
