# Константы программы
WATER_PER_KG = 30
WATER_PER_L = 1000
MAX_ATTEMPS = 4

# Приветствие
print('')
print('Здравствуйте!')
print('Предлагаем пройти тестирование для расчета ИМТ и суточной нормы воды.')
print('')

# Ввод имени
user_name = input('Ввидете ваше имя: ').title()

# Ввод возраста
for attemps_age in range(1, MAX_ATTEMPS + 1):
    try:
        age_data = input('Введите ваш возраст: ')
        user_age = int(age_data)
        if user_age <= 0:
            raise print('ОШИБКА! Возраст не может быть отрицательным.')
    except ValueError as e:
        print(f'ОШИБКА! {e} Осталось попыток {MAX_ATTEMPS - attemps_age}.')
        print('Введите количество полных лет(например 20).')
    else:
        break
else:
    print('Корректный возраст не получен.')
    print('Дальнейшие расчеты могут быть не корректны.')


# Ввод веса
for attemps_weight in range(1, MAX_ATTEMPS + 1):
    try:
        weight_data = input('Введите ваш вес: ')
        weight_data = weight_data.replace(',', '.')
        user_weight = float(weight_data)
        if user_weight <= 0:
            raise print('ОШИБКА! Вес не может быть отрицательным.')
    except ValueError as e:
        print(f'ОШИБКА! {e} Осталось попыток {MAX_ATTEMPS - attemps_weight}.')
        print('Повторите ввод веса вашего тела (осталось попыток ): ')
    else:
        break
else:
    print('Корректный вес не получен.')
    print('Дальнейшие расчеты могут быть не корректны или приведут к ошибке.')
    user_weight = None


# Ввод роста
for attemps_height in range(1, MAX_ATTEMPS + 1):
    try:
        height_data = input('Введите ваш рост: ')
        height_data = height_data.replace(',', '.')
        user_height = float(height_data)
        if user_height <= 0:
            raise print('ОШИБКА! Рост не может быть отрицательным.')
    except ValueError as e:
        print(f'ОШИБКА! {e} Осталось попыток {MAX_ATTEMPS - attemps_height}.')
        print('Повторите ввод данных вашего роста: ')
    else:
        break
else:
    print('Корректный рост не получен.')
    print('Дальнейшие расчеты могут быть не корректны или приведут к ошибке.')
    user_height = None

# расчёт индекса массы тела
bmi = user_weight / (user_height ** 2)
bmi = round(bmi, 1)

# расчет рекомендации суточно нормы потребляемой воды
water_ml = user_weight * WATER_PER_KG
water_l = water_ml / WATER_PER_L
water_l = round(water_l, 1)

# Функция позволяющая правильно вывести информацию о возрасте (год, года, лет)


def age_word(user_age: int) -> str:
    """Возвращает (год/года/лет) в зависимости от возраста."""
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
print()
print(f" - Отчет для пользователя: {user_name} {user_age} {age_form}.")
print(f" - Твой Индекс Массы Тела: {bmi}.")
print(f" - Рекомендуемая норма воды: {water_l} л. в день.")
print(" - Расчет окончен! Будьте здоровы!")
print()
