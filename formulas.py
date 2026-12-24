"""Тригонометрические формулы: sin, cos, pow()."""
import math


def sin_alpha(alpha_deg: float) -> float:
    """Синус угла в градусах."""
    return math.sin(math.radians(alpha_deg))


def cos_alpha(alpha_deg: float) -> float:
    """Косинус угла в градусах."""
    return math.cos(math.radians(alpha_deg))


def sin_double(alpha_deg: float) -> float:
    """Формула синуса двойного угла: sin(2a) = 2 * sin(a) * cos(a)."""
    a = math.radians(alpha_deg)
    return 2 * math.sin(a) * math.cos(a)


def cos_double(alpha_deg: float) -> float:
    """Формула косинуса двойного угла: cos(2a) = cos^2(a) - sin^2(a)."""
    a = math.radians(alpha_deg)
    return math.cos(a) ** 2 - math.sin(a) ** 2


def power(base: float, exp: float) -> float:
    """Возведение в степень через math.pow()."""
    return math.pow(base, exp)


if __name__ == "__main__":
    # Проверка базовых значений: sin и cos
    for angle in (30, 45, 60):
        print(f"\nУгол {angle}°:")
        print(f"  sin = {sin_alpha(angle):.4f}")
        print(f"  cos = {cos_alpha(angle):.4f}")
        print(f"  sin(2a) = {sin_double(angle):.4f}")
        print(f"  cos(2a) = {cos_double(angle):.4f}")

    # Проверка функции pow()
    print(f"\npow(2, 10) = {power(2, 10)}")
    print(f"pow(0.84, 2) = {power(0.84, 2):.4f}")