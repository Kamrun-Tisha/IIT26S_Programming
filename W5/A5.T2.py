def frameWord(Pword):
    print("*" * (len(Pword) + 4))
    print("* " + Pword + " *")
    print("*" * (len(Pword) + 4))
    return None


def main():
    print("Program starting.")
    print()

    word = input("Insert word: ")
    frameWord(word)

    print()
    print("Program ending.")
    return None


if __name__ == "__main__":
    main()