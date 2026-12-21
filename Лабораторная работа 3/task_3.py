def count_letters(text):
    letters_count = {}
    for letter in text.lower():
        if letter.isalpha():
            letters_count[letter] = letters_count.get(letter, 0) + 1
    return letters_count


def calculate_frequency(letters_count):
    total_letters = sum(letters_count.values())
    frequencies = {}
    for letter, count in letters_count.items():
        frequencies[letter] = count / total_letters
    return frequencies


text = "Мама мыла раму."
letters_count = count_letters(text)
frequencies = calculate_frequency(letters_count)

for letter, frequency in frequencies.items():
    print(f"{letter}: {frequency:.2f}")
