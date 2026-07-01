def add_quote():
    quote = input("Enter your favoirate quote: ")
    with open("quotes.txt", "a") as file:
        file.write(quote + "\n")
    print("Quote saved successfully")


def view_quotes():
    try:
        with open("quotes.txt", "r") as file:
            print("\n---- your saved quotes----")
            print(file.read())
    except FileNotFoundError:
        print("\nNo quotes found yet! Start by adding one.")


while True:
    choice = int(input("\nChoose: (1) Add quote, (2) View quotes,(q) Quit: "))
    if choice == 1:
        add_quote()
    elif choice == 2:
        view_quotes()
    else:
        print("Invalid choice,try again")
