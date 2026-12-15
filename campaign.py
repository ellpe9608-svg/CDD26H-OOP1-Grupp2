import csv
from customer import Subscriber, InvalidSubscriberDataError
from segments import DormantSubscriber, UpgradeCandidate, HeavyViewer, OtherSubscriber



class Campaign:
    REQUIRED_COLUMNS = ["customer_id", "name", "city", "plan",
                        "hours_watched_month", "days_since_last_stream"]

    def __init__(self):
        # Komposition: Campaign äger segmenten och prenumeranterna
        self.segments = [DormantSubscriber(), UpgradeCandidate(), HeavyViewer(), OtherSubscriber()]
        self.subscribers = []
        self.assignments = {}


    def add_subscriber(self, subscriber):
        for existing in self.subscribers:
            if existing.customer_id == subscriber.customer_id:
                raise InvalidSubscriberDataError(f"Kundnumret {subscriber.customer_id} finns redan")
        self.subscribers.append(subscriber)

    def find_segment(self, subscriber):
        for segment in self.segments:
            if segment.matches(subscriber):
                return segment
        return None

    def assign_all(self):
        for subscriber in self.subscribers:
            segment = self.find_segment(subscriber)
            if segment:
                self.assignments[subscriber] = segment

    def customers_in(self, segment_name):
        return [subscriber for subscriber, segment in self.assignments.items() if segment.name == segment_name]

    def count_per_segment(self):
        counts = {segment.name: 0 for segment in self.segments}
        for subscriber, segment in self.assignments.items():
            counts[segment.name] += 1
        return counts

    def load_from_csv(self, path):
        try:
            with open(path, "r", encoding="utf-8", newline="") as file:
                reader = csv.DictReader(file)

                # Kontrollera rubriken: saknas en kolumn avbryts hela inläsningen
                headers = reader.fieldnames or []
                missing = [col for col in self.REQUIRED_COLUMNS if col not in headers]
                if missing:
                    print(f"Inläsningen avbryts. Kolumner saknas: {missing}")
                    return

                # Kommer ihåg på vilken rad varje kundnummer först lästes in
                first_seen = {}

                # Läs rad för rad: en trasig rad hoppas över, resten läses
                for row_number, row in enumerate(reader, start=2):
                    try:
                        subscriber = Subscriber(
                            row["customer_id"],
                            row["name"],
                            row["city"],
                            row["plan"],
                            row["hours_watched_month"],
                            row["days_since_last_stream"],
                        )

                        # Finns kundnumret redan? Då är raden en dubblett
                        customer_id = subscriber.customer_id
                        if customer_id in first_seen:
                            raise InvalidSubscriberDataError(
                                f"Kundnumret {customer_id} finns redan, kontrollera rad {first_seen[customer_id]}"
                            )

                        self.add_subscriber(subscriber)
                        first_seen[customer_id] = row_number
                    except InvalidSubscriberDataError as e:
                        print(f"Rad {row_number} hoppas över: {e}")

        except FileNotFoundError:
            print(f"Filen {path} hittades inte.")


#Katarina/Person4 del av campaign.py
    def write_campaign_list(self, segment_name, path):
        """Skriver en CSV-fil med prenumeranter i valt segment."""
        # Kontrollera att segmentnamnet finns bland våra segment
        valid_names = [segment.name for segment in self.segments]
        if segment_name not in valid_names:
            print(f"Okänt segment: '{segment_name}'. Giltiga val är: {', '.join(valid_names)}")
            return

        customers = self.customers_in(segment_name)
        try:
            with open(path, "w", encoding="utf-8", newline="") as file:
                writer = csv.writer(file)

                # Skriv rubrikraden och därefter en rad per prenumerant i segmentet
                writer.writerow(["customer_id", "name", "plan", "hours_watched_month"])
                for customer in customers:
                    writer.writerow([
                        customer.customer_id,
                        customer.name,
                        customer.plan,
                        customer.hours_watched_month,
                    ])
        except OSError as e:
            print(f"Kunde inte skriva till filen {path}: {e}")
        else:
            print(f"Kampanjlista sparad till {path} ({len(customers)} prenumeranter).")           