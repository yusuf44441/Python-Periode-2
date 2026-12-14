def toon_menu():
    print("\n--- SCHOOLFEEST MANAGER ---")
    print("1. Registreer aanmeldingen")
    print("2. Bekijk aanmeldingen")
    print("3. Voeg muzieknummer toe aan playlist")
    print("4. Bekijk playlist")
    print("5. Verwerk betaling")
    print("6. Verwerk aanwezigheid")
    print("7. Bekijk status van een persoon")
    print("8. Einde programma")


def main():

    aanmeldingen = {}
    playlist = []

    while True:
        toon_menu()
        keuze = input("\nMaak een keuze (1-8): ").strip()


        if keuze == "1":
            invoer = input("Voer namen in (gescheiden door een komma): ")
            namen = invoer.split(",")

            for naam in namen:
                schone_naam = naam.strip().capitalize()
                if schone_naam:  
                    if schone_naam not in aanmeldingen:
                        aanmeldingen[schone_naam] = {"betaald": False, "aanwezig": False}
                        print(f"- {schone_naam} is aangemeld.")
                    else:
                        print(f"- {schone_naam} stond al op de lijst.")

        elif keuze == "2":
            print("\n--- Aangemelde personen ---")
            if not aanmeldingen:
                print("Er zijn nog geen aanmeldingen.")
            else:
                for naam in aanmeldingen:
                    print(f"- {naam}")


        elif keuze == "3":
            titel = input("Titel van het nummer: ").strip()
            artiest = input("Artiest van het nummer: ").strip()

            if titel and artiest:
                playlist.append({"titel": titel, "artiest": artiest})
                print(f"'{titel}' van {artiest} is toegevoegd aan de playlist!")
            else:
                print("Titel en artiest mogen niet leeg zijn.")

        elif keuze == "4":
            print("\n--- Feest Playlist ---")
            if not playlist:
                print("De playlist is nog leeg.")
            else:
                for index, nummer in enumerate(playlist, start=1):
                    print(f"{index}. {nummer['titel']} - {nummer['artiest']}")

        elif keuze == "5":
            naam = input("Voor welke persoon is er betaald? ").strip().capitalize()

            if naam in aanmeldingen:
                aanmeldingen[naam]["betaald"] = True
                print(f"Betaling voor {naam} is verwerkt.")
            else:
                print(f"Fout: {naam} is niet aangemeld voor het feest.")


        elif keuze == "6":
            naam = input("Welke persoon is aangekomen op het feest? ").strip().capitalize()

            if naam in aanmeldingen:
                aanmeldingen[naam]["aanwezig"] = True
                print(f"{naam} is nu geregistreerd als aanwezig.")
            else:
                print(f"Fout: {naam} staat niet op de gastenlijst.")

        elif keuze == "7":
            naam = input("Van welke naam wil je de status zien? ").strip().capitalize()

            if naam in aanmeldingen:
                betaald_tekst = "Ja" if aanmeldingen[naam]["betaald"] else "Nee"
                aanwezig_tekst = "Ja" if aanmeldingen[naam]["aanwezig"] else "Nee"

                print(f"\nStatus van {naam}:")
                print(f"- Aangemeld: Ja")
                print(f"- Betaald:   {betaald_tekst}")
                print(f"- Aanwezig:  {aanwezig_tekst}")
            else:
                print(f"{naam} is NIET aangemeld voor het feest.")

        elif keuze == "8":
            print("Programma wordt afgesloten. Veel plezier op het feest!")
            break

        else:
            print("Ongeldige keuze, typ een getal van 1 t/m 8.")


if __name__ == "__main__":
    main()