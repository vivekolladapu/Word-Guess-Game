def get_masked_word(word, guessed_letters):
    guessed_set = set(guessed_letters)

    return "".join(
        char if char.lower() in guessed_set else "_"
        for char in word
    )