VOWELS = {"а", "е", "ё", "и", "о", "у", "ы", "э", "ю", "я"}
PUNCTUATION = """.,!?;:'"()-[]{}<>@#$%^&*|/\\`~+=_"""
NUMBERS = "1234567890"
def get_text():
    return input("Введите текст для анализа:").lower()

def clean_word(word):
    return "".join(char for char in word if char not in (PUNCTUATION and NUMBERS))

def get_words(text):
    return [cleaned for word in text.split() if (cleaned := clean_word(word))]

def count_words(words):
    return sum(1 for _ in words)

def find_longest_word(words):
    return max(words, key=len)

def count_vowels(text):
    return sum(1 for char in text if char in VOWELS)

def count_word_occurrences(words):
    occurrences = {}

    for word in words:
        occurrences[word] = occurrences.get(word, 0) + 1

    return occurrences

def print_results(words_count, longest_word, vowels_count, occurrences):
    print(f"\nКоличество слов в тексте: {words_count}")

    print(f"Самое длинное слово: \"{longest_word}\" ({len(longest_word)} символов)")

    print(f"Количество гласных букв: {vowels_count}")

    print("\nВхождения каждого слова:")

    for word, count in occurrences.items():
        print(f"\"{word}\": {count} раз(а)")

def text_analysis():
    text = get_text()

    words = get_words(text)

    if not words:
        print("Ошибка! Текст не содержит слов.")

        return

    words_count = count_words(words)
    longest_word = find_longest_word(words)
    vowels_count = count_vowels(text)
    occurrences = count_word_occurrences(words)

    print_results(words_count, longest_word, vowels_count, occurrences)

text_analysis()