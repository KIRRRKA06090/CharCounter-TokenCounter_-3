import pyperclip
import re

def count_tokens_bilingual():
    # Берем текст из буфера обмена
    text = pyperclip.paste()
    
    if not text:
        print("Fck u copy the text and come back here.")
        return

    total_chars = len(text)
    
    # 1. Находим все русские буквы (кириллицу)
    cyrillic_matches = re.findall(r'[а-яА-ЯёЁ]', text)
    cyrillic_count = len(cyrillic_matches)
    
    # 2. Находим все английские буквы (латиницу)
    latin_matches = re.findall(r'[a-zA-Z]', text)
    latin_count = len(latin_matches)
    
    # 3. Остальные символы (пробелы, цифры, знаки препинания)
    other_count = total_chars - cyrillic_count - latin_count
    
    # МАГИЯ ТОКЕНОВ:
    # Кириллица: ~3 символа на токен
    # Латиница: ~4 символа на токен
    # Остальное (пробелы, цифры, код): ~2 символа на токен (очень грубо, но ближе к правде)
    estimated_tokens = (cyrillic_count / 3) + (latin_count / 4) + (other_count / 2)
    
    print("\n--- АНАЛИЗ ТОКЕНОВ (RU + EN) ---")
    print(f"Всего символов: {total_chars}")
    print(f"🇷🇺 Русских букв: {cyrillic_count} (≈ {int(cyrillic_count/3)} токенов)")
    print(f"🇬🇧 Английских букв: {latin_count} (≈ {int(latin_count/4)} токенов)")
    print(f"🔣 Знаки и пробелы: {other_count}")
    print(f"🔥 ИТОГО примерное количество токенов: {int(estimated_tokens)}")
    print("--------------------------------")

if __name__ == "__main__":
    count_tokens_bilingual()