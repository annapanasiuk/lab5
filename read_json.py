# read_json.py

import json

def main():
    filename = "people.json"

    with open(filename, "r", encoding="utf-8") as f:
        people = json.load(f)

    print(f"Вміст файлу {filename}:\n")

    # people має структуру {"Прізвище": ["Ім'я", "По батькові", рік]}
    for surname, (name, patronymic, year) in people.items():
        print(f"{surname} {name} {patronymic}, рік народження: {year}")


if __name__ == "__main__":
    main()
