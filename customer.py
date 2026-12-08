class Subscriber:
    def __init__(self, customer_id, name, city, plan, hours_watched_month, days_since_last_stream):
        self.customer_id = customer_id
        self.name = name
        self.city = city
        self.plan = plan
        self.hours_watched_month = hours_watched_month
        self.days_since_last_stream = days_since_last_stream

    def __str__(self):
        return f"{self.customer_id}: {self.name} ({self.plan})"

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if value.strip() == "":
            raise ValueError("Namnet får inte vara tomt")
        self._name = value

    @property
    def customer_id(self):
        return self._customer_id

    @customer_id.setter
    def customer_id(self, value):
        if value.strip() == "":
            raise ValueError("Kundnumret får inte vara tomt")
        self._customer_id = value

    @property
    def plan(self):
        return self._plan

    @plan.setter
    def plan(self,value):
        value = value.strip().lower() 
        if value not in ("bas", "standard", "premium"):
            raise ValueError(f"plan: okänt abonnemang '{value}'")
        self._plan = value
