import requests
from bs4 import BeautifulSoup

# URL страницы с курсом валют (сайт ЦБ РФ)
url = "https://www.cbr.ru/currency_base/daily/"

def parse_currency():
    try:
        # Отправляем GET-запрос
        response = requests.get(url)
        response.raise_for_status()  # Проверяем, нет ли ошибок

        # Парсим HTML
        soup = BeautifulSoup(response.text, 'html.parser')

        # Находим таблицу с курсами
        table = soup.find('table', {'class': 'data'})

        if table:
            rows = table.find_all('tr')
            print("Курсы валют на сегодня:")
            for row in rows[1:6]:  # Первые 5 строк после заголовка
                cols = row.find_all('td')
                if len(cols) >= 5:
                    currency = cols[1].text.strip()
                    rate = cols[4].text.strip()
                    print(f"{currency}: {rate} руб.")
        else:
            print("Таблица не найдена.")

    except requests.RequestException as e:
        print(f"Ошибка при запросе: {e}")

if __name__ == "__main__":
    parse_currency()