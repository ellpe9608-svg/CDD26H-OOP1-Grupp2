#Testkod
# from customer import Subscriber, InvalidSubscriberDataError

# s1 = Subscriber("S001", "Elin Berg", "Göteborg", "bas", 46.5, 1)
# s2 = Subscriber("S002", "Jamal Hassan", "Borås", "premium", 2.0, 21)
# s3 = Subscriber("S003", "Tove Nyström", "Göteborg", "standard", 0, 75)

# print(s1)
# print(s2)
# print(s3)

# s4 = Subscriber("S004", "    ", "Borås", "bas", 5, 1)

# print(s4)
# print(s1.name)

# s5 = Subscriber("S007", "Test", "Lund", " Premium ", "31", "3")
# print(s7.plan)


# try:
#     Subscriber("S006", "Test", "Lund", "gratis", 10, 5)
# except InvalidSubscriberDataError as e:
#     print("Fångat:", e)



#Koden för meny
from campaign import Campaign


def print_menu():
    """Skriver ut huvudmenyn."""
    print("\n--- Kampanjverktyg: Streamingtjänsten ---")
    print("1. Läs in prenumeranter från CSV")
    print("2. Visa antal prenumeranter per segment")
    print("3. Lista prenumeranter i ett segment")
    print("4. Skriv kampanjlista till CSV")
    print("5. Avsluta")


def main():
    """Huvudprogram med meny för att hantera kampanjer."""
    campaign = Campaign()

    while True:
        print_menu()
        choice = input("Välj ett alternativ (1-5): ").strip()

        if choice == "1":
            path = input("Filnamn att läsa in (Enter = subscribers.csv): ").strip()
            if not path:
                path = "subscribers.csv"

            # Nollställ tidigare listor om användaren läser in filen på nytt
            campaign.subscribers.clear()
            campaign.assignments.clear()

            campaign.load_from_csv(path)
            campaign.assign_all()
            print(f"Klart! {len(campaign.subscribers)} giltiga prenumeranter inlästa och placerade.")

        elif choice == "2":
            counts = campaign.count_per_segment()
            print("\nAntal per segment:")
            for segment_name, count in counts.items():
                print(f"- {segment_name}: {count} st")

        elif choice == "3":
            valid_names = [segment.name for segment in campaign.segments]
            print(f"Tillgängliga segment: {', '.join(valid_names)}")
            segment_name = input("Ange segmentnamn: ").strip()

            if segment_name not in valid_names:
                print(f"Okänt segment: '{segment_name}'.")
                continue

            customers = campaign.customers_in(segment_name)
            if not customers:
                print(f"Inga prenumeranter i segmentet '{segment_name}'.")
            else:
                print(f"\nPrenumeranter i {segment_name}:")
                for customer in customers:
                    print(f"  {customer}")

        elif choice == "4":
            valid_names = [segment.name for segment in campaign.segments]
            print(f"Tillgängliga segment: {', '.join(valid_names)}")
            segment_name = input("Ange segmentnamn för kampanjlistan: ").strip()
            path = input("Filnamn att spara till (t.ex. vilande.csv): ").strip()

            if not path:
                print("Du måste ange ett filnamn.")
                continue

            campaign.write_campaign_list(segment_name, path)

        elif choice == "5":
            print("Avslutar programmet.")
            break

        else:
            print("Ogiltigt val, ange en siffra mellan 1 och 5.")


if __name__ == "__main__":
    main()