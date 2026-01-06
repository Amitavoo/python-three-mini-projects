#import random module
import random

subjects = [
    "Shahrukh Khan",
    "Virat Kohli",
    "Nirmala Sitharaman",
    "Mumbai cat",
    "A group of monkeys",
    "Prime Minister Modi",
    "Auto Rickshaw Driver from Delhi"
]

actions = [
    "launches",
    "cancels",
    "dances with",
    "eats",
    "declares war on",
    "celebrates",
    "orders"
]

places_or_things = [
    "at Red Fort",
    "in Mumbai Local Train",
    "a plate of samosa",
    "inside Parliament",
    "at Ganga Ghat",
    "during IPL match",
    "at India Gate"
]

 

while True:
    headline = f"BREAKING NEWS: {random.choice(subjects)} {random.choice(actions)} {random.choice(places_or_things)}"
    print("\n" + headline)

    user_input = input("\nDo you want another headline? (yes/no): ").strip().lower()

    if user_input == "yes":
        continue
    elif user_input == "no":
        break
    else:
        print("Invalid input. Type yes or no.")

print("\nThanks for using the Fake News Headline Generator. Have a fun day!")
