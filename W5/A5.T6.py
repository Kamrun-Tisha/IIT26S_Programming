def showOptions():
    print("Options:")
    print("1.--Show count")
    print("2.--Increase count")
    print("3.--Reset count")
    print("0.--Exit")
    return None


def askChoice():
    try:
        choice = int(input("Your choice: "))
    except ValueError:
        choice = -1
    return choice


def main():
    count = 0

    print("Program starting.")

    while True:
        showOptions()
        choice = askChoice()

        if choice == 1:
            print(f"Current count -- {count}")

        elif choice == 2:
            count += 1
            print(f"Current count -- {count}")

        elif choice == 3:
            count = 0
            print(f"Current count -- {count}")

        elif choice == 0:
            print("Exiting program.")
            break

        else:
            print("Unknown option!")

        print()

    print()
    print("Program ending.")
    return None


if __name__ == "__main__":
    main()