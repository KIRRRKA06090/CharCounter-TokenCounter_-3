import pyperclip

def count_clipboard():
    # Берем текст из буфера обмена (то, что ты скопировала)
    text = pyperclip.paste()
    
    if not text:
        print("Буфер обмена пуст! Скопируй текст из чата.")
        return

    total_chars = len(text)
    chars_without_spaces = len("".join(text.split()))
    
    print("\n--- АНАЛИЗ БУФЕРА ОБМЕНА ---")
    print(f"Всего символов (с пробелами): {total_chars}")
    print(f"Символов без пробелов: {chars_without_spaces}")

# Запускаем
count_clipboard()