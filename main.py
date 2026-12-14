from campaign import Campaign

campaign = Campaign()
campaign.load_from_csv("subscribers.csv")
campaign.assign_all()

print("\nAntal inlästa:", len(campaign.subscribers))

print("\nAntal per segment:")
for name, count in campaign.count_per_segment().items():
    print(f"  {name}: {count}")

print("\nVilande prenumeranter:")
for s in campaign.customers_in("Vilande prenumerant"):
    print("  ", s)
