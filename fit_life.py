# Константы программы
WATER_PER_KG = 30
WATER_PER_L = 1000

# ввод необходимых данных для работы программы
print('Здравствуйте')
user_name = input('Ввидете ваше имя: ')
user_age = int(input('Введите ваш возраст: '))
user_weight = float(input('Введите ваш вес: '))
user_height = float(input('Введите ваш рост: '))

# расчёт индекса массы тела
bmi = user_weight / (user_height ** 2)
bmi = round(bmi, 1)

# расчет рекомендации суточно нормы потребляемой воды
water_ml = user_weight * WATER_PER_KG
water_l = water_ml / WATER_PER_L
water_l = round(water_l, 1)

# Функция позволяющая правильно вывести информацию о возрасте (год, года, лет)


def age_word(user_age: int) -> str:
    """Возвращает (год/года/лет) в зависимости от возраста"""
    user_age = abs(user_age)
    if 11 <= user_age % 100 <= 14:
        return "лет"
    word = user_age % 10
    if word == 1:
        return "год"
    if 2 <= word <= 4:
        return "года"
    return "лет"


age_form = age_word(user_age)
print(f"Отчет для пользователя: {user_name} {user_age} {age_form}")
print(f"Твой Индекс Массы Тела: {bmi}")
print(f"Рекомендуемая норма воды: {water_l} л. в день")
print("Расчет окончен. Будьте здоровы!")
