import re, random
from colorama import Fore, init

init(autoreset=True)

destinations = {
    "beaches": ["Bali", "Maldives", "Phuket"],
    "mountains": ["Swiss Alps", "Rocky Mountains", "Himalayas"],
    "cities": ["Tokyo", "Paris", "New York"]
}

jokes = [
    "Why don't programmers like nature? Too many bugs!",
    "Why did the computer go to the doctor? It had a virus!",
    "Why do travellers always feel warm? Because of all their hot spots!"
]

def normalize_input(text):
    return re.sub(r"\s+", " ", text.strip().lower())

def recommend():
    print(Fore.CYAN + "Travelbot: Beaches, Mountains or Cities?")
    preference = input(Fore.YELLOW + "You: ")
    preference = normalize_input(preference)

    if preference in destinations:
        suggestion = random.choice(destinations[preference])
        print(Fore.GREEN + f"Travelbot: How about {suggestion}?")
        print(Fore.CYAN + "Travelbot: Do you like it? (yes/no)")
        answer = input(Fore.YELLOW + "You: ").lower()

        if answer == "yes":
            print(Fore.GREEN + f"Travelbot: Great! Hope you enjoy {suggestion}!")
        elif answer == "no":
            print(Fore.RED + "Travelbot: Let's try another!")
            recommend()
        else:
            print(Fore.RED + "Travelbot: I'll suggest another destination.")
            recommend()

    else:
        print(Fore.RED + "Travelbot: Sorry, I don't have that type of destination.")
        recommend()

def packing_tips():
    tips = [
        "Pack light and bring versatile clothes.",
        "Don't forget chargers and travel adapters.",
        "Keep important documents in a safe place."
    ]
    print(Fore.BLUE + "Travelbot Packing Tip:")
    print(Fore.GREEN + random.choice(tips))

def tell_joke():
    print(Fore.MAGENTA + "Travelbot Joke:")
    print(Fore.GREEN + random.choice(jokes))

def main():
    while True:
        print(Fore.CYAN + "\nTravelbot Menu")
        print("1. Get Travel Recommendation")
        print("2. Packing Tips")
        print("3. Hear a Joke")
        print("4. Exit")

        choice = input(Fore.YELLOW + "Choose an option: ")

        if choice == "1":
            recommend()
        elif choice == "2":
            packing_tips()
        elif choice == "3":
            tell_joke()
        elif choice == "4":
            print(Fore.RED + "Travelbot: Safe travels! Goodbye!")
            break
        else:
            print(Fore.RED + "Travelbot: Invalid option.")

main()