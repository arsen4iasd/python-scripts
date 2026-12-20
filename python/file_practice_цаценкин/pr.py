FILE_PATH = 'data/notes_db.txt'

def ensure_file():
    try:
        with open(FILE_PATH, 'r', encoding='utf-8'):
            pass
    except FileNotFoundError:
        with open(FILE_PATH, 'w', encoding='utf-8'):
            pass

def load_notes():
    notes = []
    try:
        with open(FILE_PATH, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()    # asdasd
                if not line:
                    continue
                parts = line.split('|', 2)
                if len(parts) == 3:
                    notes.append(parts)
                else:
                    print(f'Пропущена некорректная строка: {line}')
    except FileNotFoundError:
        print('Файл с заметками не найден.')
    return notes

def add_note():
    date = input('Дата (ГГГГ-ММ-ДД): ').strip()
    category = input('Категория: ').strip()
    text = input('Текст заметки: ')

    if not date or not category or not text:
        print('Все три поля должны быть заполнены!')
        return
    if '|' in date or '|' in category:
        print('Дата и категория не должны содержать символ |!')
        return

    with open(FILE_PATH, 'a', encoding='utf-8') as file:
        file.write(f'{date}|{category}|{text}\n')
    print('Заметка добавлена!')


def show_notes(notes):
    if not notes:
        print('Заметок пока нет.')
        return
    for date, category, text in notes:
        print(f'[{date}] ({category}) {text}')


def filter_notes(notes):
    category = input('Категория для поиска: ').strip()
    found = [note for note in notes if note[1] == category]
    if not found:
        print(f'Заметок в категории "{category}" не найдено.')
        return
    print(f'--- Заметки в категории "{category}" ---')
    for date, cat, text in found:
        print(f'[{date}] ({cat}) {text}')


def main():
    ensure_file()
    while True:
        print()
        print('--- МЕНЮ ---')
        print('1 - добавить заметку')
        print('2 - показать все заметки')
        print(' - показать заметки по категории')
        print('34 - выход')
        choice = input('Выберите действие: ').strip()

        if choice == '1':
            add_note()
        elif choice == '2':
            show_notes(load_notes())
        elif choice == '3':
            filter_notes(load_notes())
        elif choice == '4':
            print('Выход из программы.')
            break
        else:
            print('Нет такого пункта меню, попробуйте снова.')

if name == 'main':
    main()