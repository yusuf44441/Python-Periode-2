
menu = {
    "pizza": 12.50,
    "soep": 6.00,
    "pasta": 11.00,
    "salade": 8.50,
    "ijs": 4.50
}


def toonMenu():
    print("\n--- MENU ---")
    for gerecht, prijs in menu.items():
        print(f"{gerecht.capitalize():15} €{prijs:.2f}")


def doeBestelling():
    print("\nWat wilt u bestellen?")
    bestelling = input("Gerecht: ").lower()

    if bestelling in menu:
        print(f"U heeft {bestelling} besteld.")
        print(f"De prijs is €{menu[bestelling]:.2f}")
    else:
        print("Dit gerecht staat helaas niet op het menu.")


print("Welkom bij Restaurant Yusuf!")

while True:
    print("\n--- HOOFDMENU ---")
    print("1 - Toon het menu")
    print("2 - Doe een bestelling")
    print("3 - Rond de bestelling af")

    keuze = input("Wat wilt u doen? ")

    if keuze == "1":
        toonMenu()

    elif keuze == "2":
        doeBestelling()

    elif keuze == "3":
        print("Bedankt voor uw bezoek!")
        print("Uw bestelling is afgerond.")
        break

    else:
        print("Ongeldige invoer. Kies 1, 2 of 3.")
