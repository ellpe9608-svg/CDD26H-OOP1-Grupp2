from customer import Subscriber

s1 = Subscriber("S001", "Elin Berg", "Göteborg", "bas", 46.5, 1)
s2 = Subscriber("S002", "Jamal Hassan", "Borås", "premium", 2.0, 21)
s3 = Subscriber("S003", "Tove Nyström", "Göteborg", "standard", 0, 75)

print(s1)
print(s2)
print(s3)

s4 = Subscriber("S004", "    ", "Borås", "bas", 5, 1)

print(s4)
print(s1.name)