"""Старт для лабораторної №7; Python 3, без додаткових пакетів."""

READINGS = [78, 82, 79, 83, 86, 84, 82, 74]
UPPER, LOWER = 85, 75


def fill(height_cm, distance_cm):
    if height_cm <= 0:
        raise ValueError("висота має бути додатною")
    # У початковій версії тут навмисно закладена помилкова політика.
    if distance_cm is None:
        distance_cm = height_cm
    if not 0 <= distance_cm <= height_cm:
        raise ValueError("показ поза діапазоном")
    return 100 * (height_cm - distance_cm) / height_cm


def update(percent, previous, lower, upper):
    if percent >= upper:
        return True
    if percent <= lower:
        return False
    return previous


if __name__ == "__main__":
    state = False
    for step, reading in enumerate(READINGS, start=1):
        state = update(reading, state, LOWER, UPPER)
        print(step, reading, "сигнал" if state else "нормально")

    # Додайте граничні випадки з PDF і порівняйте очікування з виходом.
    print("Перший запуск для відсутнього показу:", fill(40, None))
