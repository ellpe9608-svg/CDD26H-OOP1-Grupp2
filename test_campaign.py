from campaign import Campaign

campaign = Campaign()
campaign.load_from_csv("subscribers.csv")
print(len(campaign.subscribers), "prenumeranter inlästa")

campaign.assign_all()
print(campaign.count_per_segment())