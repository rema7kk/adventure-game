def choose(title, options):
    print("\n" + title)
    for number, text in options:
        print(f"{number}. {text}")
    while True:
        answer = input("Choose 1 or 2: ").strip()
        if answer in ("1", "2"):
            return answer
        print("Please enter 1 or 2.")


def play():
    score = 0
    has_map = False
    has_friend = False
    print("\n=== THE LOST FOREST ===")
    print("A hidden treasure is waiting beyond the old trees.")

    choice = choose("1. Where do you begin?", [
        ("1", "Follow the footprints"),
        ("2", "Follow the birds"),
    ])
    if choice == "1":
        has_map = True
        score += 10
        print("You find an old treasure map.")
    else:
        has_friend = True
        score += 10
        print("A fox offers to guide you.")

    choice = choose("2. You reach a rushing river.", [
        ("1", "Cross the wooden bridge"),
        ("2", "Build a small raft"),
    ])
    if choice == "1":
        score += 5
        print("The bridge creaks, but you cross safely.")
    else:
        score += 10
        print("The raft carries you across quickly.")

    choice = choose("3. A sleeping bear guards the trail.", [
        ("1", "Walk around quietly"),
        ("2", "Wake it and ask for help"),
    ])
    if choice == "1":
        score += 5
        print("You sneak past without trouble.")
    else:
        has_friend = True
        score += 10
        print("The bear joins you on the journey.")

    choice = choose("4. The treasure chest is finally in sight.", [
        ("1", "Open it carefully"),
        ("2", "Share it with your friend"),
    ])
    if choice == "2" and has_friend:
        ending = "THE KIND FRIEND"
        score += 20
    elif has_map or choice == "1":
        ending = "THE TREASURE FINDER"
        score += 15
    else:
        ending = "THE EMPTY-HANDED HERO"

    print(f"\nENDING: {ending} (Score: {score})")


if __name__ == "__main__":
    while True:
        play()
        if input("\nPlay again? (y/n): ").strip().lower() != "y":
            print("Thanks for playing!")
            break
