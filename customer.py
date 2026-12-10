""" Steg 4: Eget undantag (lektion 10) 
Koden läses uppifrån och ner. Om undantaget står först ser man direkt vilka fel som kan uppstå.
Det är vanlig Python-stil (PEP 8) att lägga importer och hjälpklasser, som undantag, 
högst upp och huvudklassen efter dem.
"""
class InvalidSubscriberDataError(Exception):
    pass

class Subscriber:     #klassen `Subscriber` med de sex fälten i tabellen
    def __init__(self, customer_id, name, city, plan, hours_watched_month, days_since_last_stream):
        self.customer_id = customer_id
        self.name = name
        self.city = city
        self.plan = plan
        self.hours_watched_month = hours_watched_month
        self.days_since_last_stream = days_since_last_stream

    def __str__(self):   #Här bestämmer vi hur ett objekt i clasen Subscriber kommer att se ut när det skrivs ut som text.
        return f"{self.customer_id}: {self.name} ({self.plan})"

    """Alla properties och setters ska ligga inuti klassen, 
    eftersom de definierar hur klassens attribut ska hämtas, ändras och valideras. 
    På så sätt bestämmer vi också vilka värden som är godtagbara."""

    @property            
    def name(self):                 
        return self._name

    @name.setter          #definierar hur ett attribut får ändras och vilka värden som accepteras
    def name(self, value):
        if value.strip() == "":
            raise InvalidSubscriberDataError("Namnet får inte vara tomt")
        self._name = value

    @property
    def customer_id(self):
        return self._customer_id

    @customer_id.setter
    def customer_id(self, value):
        if value.strip() == "":
            raise InvalidSubscriberDataError("Kundnumret får inte vara tomt")
        self._customer_id = value

    @property
    def plan(self):
        return self._plan

    @plan.setter             #Giltiga värden är `bas`, `standard` och `premium`. Allt annat är ogiltigt.
    def plan(self,value):
        value = value.strip().lower() 
        if value not in ("bas", "standard", "premium"):
            raise InvalidSubscriberDataError(f"Plan: ett ogiltigt abonnemang '{value}'")
        self._plan = value

    @property
    def hours_watched_month(self):
        return self._hours_watched_month
        
    @hours_watched_month.setter
    def hours_watched_month(self, value):
        try:
            value = float(value)
        except ValueError:
            raise InvalidSubscriberDataError(f"Antal timmar per månad: {value} är inte ett tal")
        if value < 0:
            raise InvalidSubscriberDataError(f"Antal timmar per månad: {value} får inte vara ett negativt tal")
        self._hours_watched_month = value

    @property
    def days_since_last_stream(self):
        return self._days_since_last_stream

    @days_since_last_stream.setter
    def days_since_last_stream(self, value):
        try:
            value = int(value)
        except ValueError:
            raise InvalidSubscriberDataError(f"Antal dagar sedan senaste streaming: {value} är inte ett tal")
        if value < 0:
            raise InvalidSubscriberDataError(f"Antal dagar sedan senaste streaming: {value} får inte vara ett negativt tal")
        self._days_since_last_stream = value
