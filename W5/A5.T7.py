DELIMITER = ","


def collectWords():
    words = ""

    while True:
        word = input("Insert word (empty stops): ")

        if word == "":
            break

        if words == "":
            words = word
        else:
            words = words + DELIMITER + word

    return words


def analyseWords(PWords):
    wordList = PWords.split(DELIMITER)

    wordCount = len(wordList)
    characterCount = sum(len(word) for word in wordList)

    if wordCount > 0:
        averageLength = characterCount / wordCount
    else:
        averageLength = 0

    print(f"-- {wordCount} Words")
    print(f"-- {characterCount} Characters")
    print("-- {:.2f} Average word length".format(averageLength))

    return None


def main():
    print("Program starting.")

    words = collectWords()
    analyseWords(words)

    print("Program ending.")
    return None


if __name__ == "__main__":
    main()