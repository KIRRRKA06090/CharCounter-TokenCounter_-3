import requests
from bs4 import BeautifulSoup

def count_chars_from_web(url):
    try:
        print(f"Стучимся на сайт: {url} ...")
        
        # 1. Скачиваем страницу (как браузер, но без окон)
        response = requests.get(url)
        # Проверяем, что сайт ответил (а не выдал ошибку 404)
        response.raise_for_status()
        
        # 2. Варим наш "красивый суп" из HTML-кода
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # 3. Вытаскиваем только текст (без тегов <div>, <p> и т.д.)
        raw_text = soup.get_text()
        
        # 4. Очищаем текст от лишних переносов строк и пробелов
        # Метод split() разбивает текст по пробелам, а join() склеивает обратно
        clean_text = " ".join(raw_text.split())
        
        # 5. Считаем символы
        total_chars = len(clean_text)
        
        print("--- РЕЗУЛЬТАТ ---")
        print(f"Всего символов на странице: {total_chars}")
        
        # Покажем кусочек текста для проверки (первые 100 символов)
        print(f"Начало текста: {clean_text[:100]}...")
        
    except requests.exceptions.RequestException as e:
        print(f"Ошибка сети: Не удалось загрузить сайт. Проверь VPN или ссылку. ({e})")
    except Exception as e:
        print(f"Произошла ошибка: {e}")

# --- ЗАПУСК ---
# Давай проверим статью про мангустов (раз мы недавно про них читали!)
test_url = "https://example.com"

count_chars_from_web(test_url)