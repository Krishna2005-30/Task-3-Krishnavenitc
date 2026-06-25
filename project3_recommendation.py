print("=== AI Recommendation System ===")

while True:
    choice = input("\nEnter your interest (movies, music, sports, books) or 'exit': ").lower()

    if choice == "movies":
        print("Recommended Movies:")
        print("- Avengers")
        print("- Interstellar")
        print("- Inception")

    elif choice == "music":
        print("Recommended Music:")
        print("- Pop Songs")
        print("- Classical Music")
        print("- Lo-fi Beats")

    elif choice == "sports":
        print("Recommended Sports:")
        print("- Cricket")
        print("- Football")
        print("- Badminton")

    elif choice == "books":
        print("Recommended Books:")
        print("- Harry Potter")
        print("- The Alchemist")
        print("- Atomic Habits")

    elif choice == "exit":
        print("Thank you for using the AI Recommendation System!")
        break

    else:
        print("Sorry! No recommendations available.")