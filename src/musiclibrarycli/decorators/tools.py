import functools


def log_calls(func):
    """Декоратор, выводящий информацию о вызовах функции"""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[LOG] Вызов '{func.__name__}' с аргументами {args}, {kwargs}")
        result = func(*args, **kwargs)
        print(f"[LOG] Результат: {result}")
        return result
    return wrapper


def count_calls(func):
    """Декоратор, подсчитывающий количество вызовов функции"""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)
    wrapper.call_count = 0
    return wrapper


def retry(times=3):
    """Декоратор с параметром, повторяющий вызов при исключении
    Args:
        times (int): Максимальное количество попыток выполнения
    Returns:
        function: Декоратор для исходной функции
    """
    if times < 1:
        raise ValueError("Количество попыток должно быть не меньше 1")

    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempt == times:
                        raise
                    print(f"[RETRY] Вызов '{func.__name__}' не удался. Повторная попытка {attempt + 1}/{times}")
        return wrapper
    return decorator