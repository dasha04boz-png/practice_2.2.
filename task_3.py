import requests
import json
import os


def load_currencies():
    try:
        url = "https://www.cbr-xml-daily.ru/daily_json.js"
        response = requests.get(url, timeout=10)
        response.encoding = 'utf-8'
        data = response.json()
        return data['Valute']
    except requests.exceptions.ConnectionError:
        print("нет подключения")
        return None
    except Exception as e:
        print(f"ошибка при загрузке данных: {e}")
        return None


def print_currency(currency_code, currency_data):
    print(
        f"{currency_code}: {currency_data['Name']} - {currency_data['Value']} руб. за {currency_data['Nominal']} ед.")


def print_all_currencies(currencies):
    if not currencies:
        print("данных о валютах нет")
        return

    print("\n" + "~" * 60)
    print(f"{'код':<6} {'название':<40} {'курс':<15} {'номинал':<10}")
    print("~" * 60)

    for code, data in currencies.items():
        name_short = data['Name'][:38] + ".." if len(data['Name']) > 38 else data['Name']
        print(f"{code:<6} {name_short:<40} {data['Value']:<15.2f} {data['Nominal']:<10}")
    print("~" * 60)


def find_currency_by_code(currencies):
    code = input("введите код валюты (это те самые 3 заглавные латинские буквы): ").upper()

    if code in currencies:
        print("найдена валюта:")
        print_currency(code, currencies[code])
    else:
        print(f"валюта с кодом {code} не найдена")


def load_groups():
    try:
        if os.path.exists('save.json'):
            with open('save.json', 'r', encoding='utf-8') as f:
                return json.load(f)
        return {}
    except Exception as e:
        print(f"ошибка в загрузке групп: {e}")
        return {}


def save_groups(groups):
    try:
        with open('save.json', 'w', encoding='utf-8') as f:
            json.dump(groups, f, ensure_ascii=False, indent=2)
        print("группы сохранены в save.json")
    except Exception as e:
        print(f"ошибка при сохранении групп: {e}")


def create_group(groups):
    name = input("введите название группы: ").strip()

    if not name:
        print("название должно иметь хотя бы 1 букву")
        return

    if name in groups:
        print(f"группа '{name}' уже есть")
        return

    groups[name] = []
    print(f"группа '{name}' создана")


def show_all_groups(groups):
    if not groups:
        print("групп нет")
        return

    print("\n СОЗДАННЫЕ ГРУППЫ \n")
    for group_name, currencies in groups.items():
        if currencies:
            print(f"  - {group_name}: {', '.join(currencies)}")
        else:
            print(f"  - {group_name}: пусто")


def add_currency_to_group(groups, currencies):
    if not groups:
        print("для начала нужно создать группу")
        return

    print("доступные группы:")
    for i, group_name in enumerate(groups.keys(), 1):
        print(f" {i}. {group_name}")

    try:
        choice = int(input("выберите номер группы: ")) - 1
        group_name = list(groups.keys())[choice]
    except (ValueError, IndexError):
        print("выбрана не та группа")
        return

    code = input(
        "введите код валюты (это те самые 3 заглавные латинские буквы): ").upper()

    if code not in currencies:
        print(f"валюта с кодом {code} не найдена")
        return

    if code in groups[group_name]:
        print(f"валюта '{code}' уже есть в группе '{group_name}'")
        return

    groups[group_name].append(code)
    print(f"валюта '{code}' добавлена в '{group_name}'")


def remove_currency_from_group(groups):
    if not groups:
        print("групп нет")
        return

    non_empty_groups = {name: codes for name, codes in groups.items() if codes}
    if not non_empty_groups:
        print("групп с валютами нет")
        return

    print("\n группы с валютами \n")
    for i, (group_name, codes) in enumerate(non_empty_groups.items(), 1):
        print(f" {i}. {group_name}: {', '.join(codes)}")

    try:
        choice = int(input("введите номер группы: ")) - 1
        group_name = list(non_empty_groups.keys())[choice]
    except (ValueError, IndexError):
        print("неверный выбор группы")
        return

    code = input(f"для удаления валюты из группы '{group_name}' введите её код: ").upper()

    if code not in groups[group_name]:
        print(f"валюты '{code}' нет в группе '{group_name}'")
        return

    groups[group_name].remove(code)
    print(f"валюта '{code}' удалена из группы '{group_name}'")


def groups_menu(groups, currencies):
    while True:
        print("~" * 30)
        print("УПРАВЛЕНИЕ ГРУППАМИ ВАЛЮТ")
        print("~" * 30)
        print("1. Создать новую группу")
        print("2. Показать все группы")
        print("3. Добавить валюту в группу")
        print("4. Удалить валюту из группы")
        print("5. Вернуться в главное меню")
        print("~" * 30)

        choice = input("\nвведите номер действия: ")

        match choice:
            case '1':
                create_group(groups)
            case '2':
                show_all_groups(groups)
            case '3':
                add_currency_to_group(groups, currencies)
            case '4':
                remove_currency_from_group(groups)
            case '5':
                save_groups(groups)
                break
            case _:
                print("этого действия нет в списке")


def main():
    print("~" * 30)
    print("КУРСЫ ВАЛЮТ ЦБ РФ")
    print("~" * 30)

    currencies = load_currencies()
    if currencies is None:
        print("не удалось загрузить данные о валютах")
        return

    groups = load_groups()
    if groups:
        print(f"загружено {len(groups)} групп из save.json")

    while True:
        print("\n" + "~" * 30)
        print("ГЛАВНОЕ МЕНЮ")
        print("~" * 30)
        print("1. Показать все валюты")
        print("2. Найти валюту по коду")
        print("3. Управление группами валют")
        print("4. Выйти и сохранить")

        choice = input("\nВыберите действие (1-4): ")

        match choice:
            case '1':
                print_all_currencies(currencies)
            case '2':
                find_currency_by_code(currencies)
            case '3':
                groups_menu(groups, currencies)
            case '4':
                save_groups(groups)
                print("программа завершена")
                break
            case _:
                print("этого действия нет в списке")

        input("\n[чтобы продолжить нажмите enter]")


if __name__ == "__main__":
    main()