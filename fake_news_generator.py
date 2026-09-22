import random

subjects = ["A rogue AI", "The Deep State", "A tech billionaire", "A time-traveling senator", "An alien whistleblower", "A rogue scientist", "The ghost of a Victorian child", "Area 51 staff", "An angry mob of influencers", "A Hollywood A-lister", "A weaponized Karen", "An underground society of cats", "A sentient toaster", "Your local cryptid", "A delivery drone gone rogue", "An undercover barista"]
actions = ["secretly replaces", "accidentally leaks blueprints for", "quietly bans", "fakes a broadcast of", "summons a portal into", "clones a duplicate of", "teleports", "accidentally deletes", "declares war on", "demands a public apology from", "sues the concept of", "hijacks the live feed of", "falsifies historical records about", "trades stock options with", "accidentally hypnotizes", "launches an investigation into"]
objects = ["the moon's database", "classified lizard-people documents", "all organic coffee", "the internet grid", "a local Walmart", "the local gravitational pull", "a parallel universe", "a fast-food drive-thru", "a minor national holiday", "the morning news anchors", "tuesday afternoons", "a local dog park", "the town's water supply", "a flock of aggressive pigeons", "the Mayor's secret diary", "leftover birthday cake"]

while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    object = random.choice(objects)

    headline = f"BREAKING NEWS : {subject} {action} {object}"
    print("\n", headline)

    user_input = input("Would to like to see more NEWS? Y or N")
    if user_input == 'N':
        break

print("Thank you for the Day")

