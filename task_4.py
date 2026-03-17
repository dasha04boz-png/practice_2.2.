import requests

HEADERS = {
    'User-Agent': 'Python-App/1.0',
    'Accept': 'application/vnd.github.v3+json'
}


def get_user_profile(username):
    try:
        url = f"https://api.github.com/users/{username}"
        response = requests.get(url, headers=HEADERS, timeout=10)

        if response.status_code == 200:
            data = response.json()

            print("\n" + "~" * 35, f"\nимя: {data.get('name', 'не указано')}",
                  f"\nссылка: {data.get('html_url', 'нет')}",
                  f"\nпубличных репозиториев: {data.get('public_repos', 0)}",
                  f"\nпубличных обсуждений (gists): {data.get('public_gists', 0)}",
                  f"\nподписок (following): {data.get('following', 0)}",
                  f"\nподписчиков (followers): {data.get('followers', 0)}", "\n" + "~" * 35)

        elif response.status_code == 404:
            print(f"пользователь '{username}' не найден")
        else:
            print(f"ошибка {response.status_code}: {response.text}")

    except requests.exceptions.ConnectionError:
        print("нет подключения к интернету")
    except Exception as e:
        print(f"ошибка {e}")


def get_user_repos(username):
    try:
        url = f"https://api.github.com/users/{username}/repos"
        params = {
            'sort': 'updated',
            'per_page': 100,
            'page': 1
        }

        response = requests.get(url, headers=HEADERS, params=params, timeout=10)

        if response.status_code == 200:
            repos = response.json()

            if not repos:
                print(f"у пользователя '{username}' нет репозиториев")
                return

            print("\n" + "~" * 35, f"РЕПОЗИТОРИИ ПОЛЬЗОВАТЕЛЯ {username}", "~" * 35)

            for repo in repos:
                print(f"\n название: {repo['name']}", f"\n ссылка: {repo['html_url']}",
                      f"\n просмотры: {repo['watchers_count']}",
                      f"\n язык: {repo.get('language', 'не указан')}",
                      f"\n видимость: {'публичный' if not repo['private'] else 'приватный'}",
                      f"\n ветка по умолчанию: {repo['default_branch']}",
                      f"\n кол-во звёзд: {repo['stargazers_count']}",
                      f"\n кол-во копий: {repo['forks_count']}", "\n" + "~" * 35)

        elif response.status_code == 404:
            print(f"пользователь '{username}' не найден")
        else:
            print(f"ошибка {response.status_code}: {response.text}")

    except requests.exceptions.ConnectionError:
        print("нет подключения к интернету")
    except Exception as e:
        print(f"ошибка {e}")


def search_repositories(query):
    try:
        url = "https://api.github.com/search/repositories"
        params = {
            'q': query,
            'sort': 'stars',
            'order': 'desc',
            'per_page': 10
        }

        response = requests.get(url, headers=HEADERS, params=params, timeout=10)

        if response.status_code == 200:
            data = response.json()

            print(f"\nнайдено: {data['total_count']} репозиториев\n")

            if data['total_count'] == 0:
                print("ничего не найдено")
                return

            for i, repo in enumerate(data['items'][:10], 1):
                print("\n" + "~" * 35, f"\n{i}. {repo['name']}", f"\nвладелец: {repo['owner']['login']}",
                      f"\nссылка: {repo['html_url']}", f"\nзвёзды: {repo['stargazers_count']}",
                      f"\nязык: {repo.get('language', 'не указан')}",
                      f"\nописание: {repo.get('description', 'нет описания')[:100]}...", "\n" + "~" * 35 + "\n")

        elif response.status_code == 403 and 'rate limit' in response.text.lower():
            print("превышен лимит запросов к API")
        else:
            print(f"ошибка {response.status_code}: {response.text}")

    except requests.exceptions.ConnectionError:
        print("нет подключения к интернету")
    except Exception as e:
        print(f"ошибка {e}")


def main():
    while True:
        print("\n" + "~" * 35, "главное меню", "~" * 35, "\n1. просмотр профиля", "\n2. получение репозиториев",
              "\n3. поиск репозиториев по названию", "\n4. закрыть программу")

        choice = input("\nвведите номер действия: ")

        match choice:
            case '1':
                username = input("введите юзер пользователя: ").strip()
                if username:
                    get_user_profile(username)
                else:
                    print("юзер это то что под именем")

            case '2':
                username = input("введите имя пользователя: ").strip()
                if username:
                    get_user_repos(username)
                else:
                    print("имя не может быть пустым")

            case '3':
                query = input("введите название репозитория: ").strip()
                if query:
                    search_repositories(query)
                else:
                    print("строка не может быть пустой")

            case '4':
                print("программа завершена")
                break

            case _:
                print("этого действия нет в списке")

        input("\n[для продолжения нажмите enter]")


if __name__ == "__main__":
    main()