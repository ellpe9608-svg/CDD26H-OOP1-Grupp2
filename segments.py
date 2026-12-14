class Segment:
    def __init__(self, name, description):
        self.name = name
        self.description = description

    def matches(self, customer):
        raise NotImplementedError("Subclasses must implement matches().")

    def __str__(self):
        return f"{self.name}: {self.description}"


class DormantSubscriber(Segment):
    def __init__(self):
        super().__init__(
            "Vilande prenumerant",
            "Det här har du missat-utskick",
        )

    def matches(self, customer):
        return customer.days_since_last_stream >= 30


class UpgradeCandidate(Segment):
    def __init__(self):
        super().__init__(
            "Uppgraderingskandidat",
            "Erbjudande om standard eller premium",
        )

    def matches(self, customer):
        return customer.plan == "bas" and customer.hours_watched_month >= 20


class HeavyViewer(Segment):
    def __init__(self):
        super().__init__(
            "Storkonsument",
            "Tidig tillgång till nya serier",
        )

    def matches(self, customer):
        return customer.hours_watched_month >= 30


class OtherSubscriber(Segment):
    def __init__(self):
        super().__init__(
            "Övriga",
            "Ingen kampanj just nu",
        )

    def matches(self, customer):
        return True

#from segments import DormantSubscriber
# print(DormantSubscriber())