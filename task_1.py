# Лабораторная №0: Первичная инициализация
# Курс: Основы теории систем
# Студент: Абдулжелилов Мурад Магомедович

def get_system_info():
    """
    Эта функция должна вернуть словарь с информацией о вашей "системе".
    """
    system_info = {
        "student_name": "Абдулжелилов Мурад Магомедович",
        "academic_group": "ИВТИИбд-11",
        "github_link": "https://github.com/Ragnarek05"
    }
    return system_info

# Вывод информации для проверки
if __name__ == "__main__":
    info = get_system_info()
    print("Информация о системе:")
    for key, value in info.items():
        print(f"- {key}: {value}")