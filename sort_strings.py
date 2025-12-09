# sort_strings.py

def is_ukrainian_word(s: str) -> bool:
    """Перевіряє, чи починається слово з української літери."""
    uk_letters = "АБВГҐДЕЄЖЗИІЇЙКЛМНОПРСТУФХЦЧШЩЬЮЯ" \
                 "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"
    # беремо перший алфавітний символ
    for ch in s:
        if ch.isalpha():
            return ch in uk_letters
    # якщо немає літер – вважаємо неукраїнським
    return False


def sort_key(s: str):
    """
    Ключ сортування:
    0 – українські слова (не залежить від регістру),
    1 – латиниця та інше.
    Всередині груп – звичайне алфавітне сортування (без урахування регістру).
    """
    group = 0 if is_ukrainian_word(s) else 1
    return (group, s.casefold())


def main():
    words = [
        "English",
        "інформація",
        "android",
        "Windows",
        "Добрий день",
        "матриця",
        "актова зала",
        "біоресурси",
        "єдиний",
        "кава",
        "інститут",
        "Історія України",
        "їжак",
        "Європа",
        "apple"
    ]

    print("Заданий список:")
    print(words)

    sorted_words = sorted(words, key=sort_key)

    print("\nВідсортований список:")
    print(sorted_words)


if __name__ == "__main__":
    main()
