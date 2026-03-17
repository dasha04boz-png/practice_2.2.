import requests

urls = [
    "https://github.com/",
    "https://www.binance.com/en",
    "https://tomtit.tomsk.ru/",
    "https://jsonplaceholder.typicode.com/",
    "https://moodle.tomtit-tomsk.ru/"
]

print("~"*27)
print("проверка доступности сайтов")
print("~"*27)

for url in urls:
    status_text = "неизвестно"
    code_status = "-"
    try:
        response = requests.get(url, timeout=5)
        code_status = response.status_code

        match code_status:
            case 200:
                status_text = "доступен"
            case 403:
                status_text = "вход запрещён"
            case 404:
                status_text = "не найден"
            case _ if 500 <= code_status < 600:
                status_text = "ошибка сервера"
            case _:
                status_text = "статус неопределён"

    except requests.exceptions.ConnectionError:
        status_text = "не доступен"
        code_status = "-"

    except requests.exceptions.Timeout:
        status_text = "временно недоступен"
        code_status = "-"

    except requests.exceptions.RequestException as e:
        status_text = "ошибка"
        code_status = "-"
        print(e)

    print(f"{url} - {status_text} - {code_status}")

print("~"*27)
print("проверка завершена")