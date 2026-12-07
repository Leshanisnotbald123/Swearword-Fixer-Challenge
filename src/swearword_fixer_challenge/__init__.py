"""
This is a swearword function that will follow Mr. Winikka's rules and return the word censored correctly.

Leshan K.
"""

def swearword_fixer(word):
    word = word.strip()

    strip_word = word
    strip_word = strip_word.replace(" ", "")
    if len(strip_word) != 4:
        return word

    new_word = word
    swear_letters = {"a" : "@", "e" : "#", "i" : "!", "o" : "*", "u" : "^"}

    letter_num = 0
    while letter_num < len(new_word):
        letter = word[letter_num]
        if letter.lower() in ["a", "e", "i", "o", "u"]:
            new_word = new_word.replace(letter.lower(), swear_letters[letter.lower()])

        letter_num += 1

    return new_word

print(swearword_fixer("  M     a     t t    "))

