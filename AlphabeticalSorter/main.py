from ast import List

alphabet: List[str] = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'ä', 'ö', 'ü', 'ß']
alphabet_numbered = {letter: index for index, letter in enumerate(alphabet, start=1)}
numbered_alphabet = {index: letter for index, letter in enumerate(alphabet, start=1)}


def input_word():
    while True:
        user_input: str = input("Enter a word: ")
        user_input.strip()
        if user_input == "":
            print("Please enter a word")
        else:
            return user_input


def word_to_number(word):
    word_as_number = []

    for letter in word:
        if letter not in alphabet:
            raise Exception("Not a valid letter")
        index = alphabet_numbered.get(letter)
        word_as_number.append(index)

    return word_as_number


def number_to_word(numbered_word):
    sorted_word = []
    for number in numbered_word:
        sorted_word.append(numbered_alphabet.get(number))

    return sorted_word


def word_sorting(word):
    if len(word) <= 1:
        return word

    word_as_number = word_to_number(word)

    word_as_number.sort()
    sorted_word = number_to_word(word_as_number)
    return sorted_word


while True:
    word_input = input_word()
    sorted_list = word_sorting(word_input)

    print(f"Sorted Word: {sorted_list}")










