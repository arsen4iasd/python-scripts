import os

if not os.path.exists('data'):
    os.makedirs('data')


with open('data/notes.txt', 'w', encoding='utf-8') as f:
    f.write("НОВАЯ ЗАПИСЬ\n")
with open('data/notes.txt', 'a', encoding='utf-8') as f:
    f.write("Купить молоко\n")
    f.write("Позвонить маме\n")
    f.write("Сдать домашку")

with open('data/sample.txt', 'w', encoding='utf-8') as f:
    f.write("Первая строка\nВторая строка\nТретья строка")

with open('data/sample.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()
    longest_word = ""
    for line in lines:
        for word in line.split():
            if len(word) > len(longest_word):
                longest_word = word
print("Самое длинное слово:", longest_word)


try:
    with open('data/non_existent.txt', 'r', encoding='utf-8') as f:
        pass
except FileNotFoundError:
    print("Файл не найден, ошибка перехвачена")


with open('data/mixed.txt', 'w', encoding='utf-8') as f:
    f.write("Hello, мир! 123")

with open('data/mixed.txt', 'r', encoding='utf-8') as f:
    text = f.read()
    print("Текст:", text, "| Длина:", len(text))

try:
    with open('data/mixed.txt', 'r', encoding='ascii') as f:
        f.read()
except UnicodeDecodeError:
    print("Ошибка декодирования ASCII")


with open('data/config.ini', 'w', encoding='utf-8') as f:
    f.write("# Настройки\ntheme = dark\nlanguage = ru\nautosave = True\nfont_size = 14\nusername = admin\nquery = a=1&b=2")

def read_config(filename):
    config = {}
    with open(filename, 'r', encoding='utf-8') as file:
        for line in file:
            line = line.strip()
            if not line or line.startswith('#') or '=' not in line:
                continue
            key, value = line.split('=', 1)
            config[key.strip()] = value.strip()
    return config

settings = read_config('data/config.ini')
print("Тема:", settings.get('theme'), "Язык:", settings.get('language'))


with open('data/settings.ini', 'w', encoding='utf-8') as f:
    f.write("# Версия\nversion = 3\n# Окно\nwidth = 800\nheight = 600\ntitle = Моё приложение\n# Отладка\ndebug = True\ndebug_level = 2")

settings2 = read_config('data/settings.ini')
numeric_keys = []
total = 0
for k, v in settings2.items():
    try:
        num = int(v)
        numeric_keys.append(k)
        total += num
    except ValueError:
        pass
print("Числовые ключи:", numeric_keys, "Сумма:", total)

settings2['debug_level'] = 5
with open('data/settings.ini', 'w', encoding='utf-8') as f:
    for k, v in settings2.items():
        f.write(f"{k} = {v}\n")