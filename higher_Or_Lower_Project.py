import random
from game_data import data
from art import logo, vs

a = random.randint(0, len(data) - 1)
score = 0

while True:

    b = random.randint(0, len(data) - 1)
    while b == a:
        b = random.randint(0, len(data) - 1)

    print(logo)

    if score != 0:
        print(f"You're right! Current score: {score}")

    print(f"Compare A: {data[a]["name"]}, a {data[a]["description"]}, from {data[a]["country"]}.")
    print(vs)
    print(f"Against B: {data[b]["name"]}, a {data[b]["description"]}, from {data[b]["country"]}.")

    if input("Who has more followers? Type 'A' or 'B': ").lower() == "a":
        choice = a
    else:
        choice = b

    if data[choice]["follower_count"] == max([data[a]["follower_count"], data[b]["follower_count"]]):
        a = b
        score += 1
        print("\n" * 40)
    else:
        print("\n" * 40)
        print(logo)
        print(f"Sorry, that's wrong. Final score: {score}")
        break

