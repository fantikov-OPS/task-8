
INCH_TO_CM = 2.54
MILE_TO_KM = 1.609344
LB_TO_KG = 0.45359237
OZ_TO_G = 28.349523125
US_GALLON_TO_L = 3.785411784
US_PINT_TO_L = 0.473176473


def inches_to_cm(value: float) -> float:
    return value * INCH_TO_CM

def cm_to_inches(value: float) -> float:
    return value / INCH_TO_CM

def miles_to_km(value: float) -> float:
    return value * MILE_TO_KM

def km_to_miles(value: float) -> float:
    return value / MILE_TO_KM

def pounds_to_kg(value: float) -> float:
    return value * LB_TO_KG

def kg_to_pounds(value: float) -> float:
    return value / LB_TO_KG

def ounces_to_grams(value: float) -> float:
    return value * OZ_TO_G

def grams_to_ounces(value: float) -> float:
    return value / OZ_TO_G

def gallons_to_liters(value: float) -> float:
    return value * US_GALLON_TO_L

def liters_to_gallons(value: float) -> float:
    return value / US_GALLON_TO_L

def pints_to_liters(value: float) -> float:
    return value * US_PINT_TO_L

def liters_to_pints(value: float) -> float:
    return value / US_PINT_TO_L

CONVERTERS = {
    1: ("Дюймы → сантиметры", inches_to_cm),
    2: ("Сантиметры → дюймы", cm_to_inches),
    3: ("Мили → километры", miles_to_km),
    4: ("Километры → мили", km_to_miles),
    5: ("Фунты → килограммы", pounds_to_kg),
    6: ("Килограммы → фунты", kg_to_pounds),
    7: ("Унции → граммы", ounces_to_grams),
    8: ("Граммы → унции", grams_to_ounces),
    9: ("Галлоны → литры", gallons_to_liters),
    10: ("Литры → галлоны", liters_to_gallons),
    11: ("Пинты → литры", pints_to_liters),
    12: ("Литры → пинты", liters_to_pints),
}


def main() -> None:
    while True:
        print("\nВыберите тип перевода (1–12) или 0 для выхода:")
        for num, (title, _) in CONVERTERS.items():
            print(f"  {num}. {title}")

        choice_raw = input("Ваш выбор: ").strip()

        if choice_raw == "0":
            print("Выход из программы.")
            break

        if not choice_raw.isdigit():
            print("Ошибка: введите целое число от 1 до 12 или 0 для выхода.")
            continue

        choice = int(choice_raw)
        if choice < 1 or choice > 12:
            print("Ошибка: число должно быть от 1 до 12 (или 0 для выхода).")
            continue

        title, func = CONVERTERS[choice]
        value_raw = input(f"Введите численное значение для «{title}»: ").strip()
        s = value_raw.replace(",", ".")
        if s.count(".") > 1:
            print("Ошибка: введите корректное число.")
            continue
        if s.startswith("-"):
            sign, body = "-", s[1:]
        else:
            sign, body = "", s
        if body == "" or not body.replace(".", "").isdigit():
            print("Ошибка: введите корректное число.")
            continue

        value = float(sign + body)
        result = func(value)
        print(f"Результат: {result}")


if __name__ == "__main__":
    main()
