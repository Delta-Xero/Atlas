import pycountry
import random

print("RULES")
print("1. You can only enter valid country names.")
print("2. You cannot enter the same country name more than once.")

countries = [country.name for country in pycountry.countries]
used = []
while True:

    country = input("Enter a country name: ").title()

    # Check duplicate
    if country in used:
        print("You already used this country.")
        print("GAME OVER")
        break

    # Check validity
    if country not in countries:
        print("Invalid country name.")
        print("GAME OVER")
        break

    # Save player's country
    used.append(country)
    countries.remove(country)

    # Get last letter
    last_letter = country[-1].lower()

    # Find matching countries
    possible = []

    for c in countries:
        if c.lower().startswith(last_letter):
            possible.append(c)

    # Computer loses
    if len(possible) == 0:
        print("No country found.")
        print("YOU WIN!")
        break

    # Computer chooses
    computer = random.choice(possible)

    print("Computer chose:", computer)

    used.append(computer)
    countries.remove(computer)

    # Player must continue from computer's last letter
    next_letter = computer[-1].lower()

    print("Next country must start with:", next_letter.upper())