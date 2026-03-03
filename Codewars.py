# задача 7: Codewars "Remove the minimum" (7 kyu)
# Напиши функцию remove_smallest,
# которая принимает кортеж чисел и возвращает новый кортеж без наименьшего значения.
# Если несколько одинаковых минимальных значений - удалить только одно (первое).
# Если кортеж пустой - вернуть пустой кортеж.

# def remove_smallest(numbers):
#     nums = list(numbers)
#     for a in nums:
#         if a == min(nums):
#             nums.remove(a)
#             break
#     return tuple(nums)

# def remove_smallest(numbers):
#     if not numbers:  # Если кортеж пустой
#         return ()
#
#     min_index = numbers.index(min(numbers))  # Индекс первого минимума
#     return numbers[:min_index] + numbers[min_index + 1:]  # Срезы
# # #Тесты должны проходить:
# print(remove_smallest((1, 2, 3, 1, 2)))
# print(remove_smallest((5, 3, 2, 4, 2)))
# print(remove_smallest((10,)))
# print(remove_smallest(()))


# Задача 8: Tuple to dictionary
# Задача: Напиши функцию tuples_to_dict, которая принимает список кортежей (ключ, значение) и возвращает словарь.

# def tuples_to_dict(tuples_list):
#     for key, value in tuples_list:  # Распаковываем по 2 значения
#         print(f'key: {key}, value: {value}')
#     return dict(tuples_list)
#
# def tuples_to_dict(tuples_list):
#     result = {}  # Создаём пустой словарь
#     for key, value in tuples_list:  # Распаковываем каждый кортеж
#         result[key] = value  # Добавляем в словарь
#     return result
# #Тесты должны проходить:
# data = [("name", "Иван"), ("age", 25), ("city", "Москва")]
# result = tuples_to_dict(data)
# print(result)


# Задача 9: Highest and Lowest
# Задача: Напиши функцию high_and_low,
# которая принимает строку чисел,
# разделённых пробелами, и возвращает строку "максимум минимум".


# def high_and_low(numbers_str):
#     # Разделяем строку на список подстрок
#     parts = numbers_str.split()
#
#     # Создаем список для чисел
#     nums = []
#
#     # Заполняем его числами с помощью обычного цикла
#     for n in parts:
#         nums.append(int(n))
#
#     # Находим максимум и минимум
#     maximum = max(nums)
#     minimum = min(nums)
#
#     # Возвращаем результат в виде строки
#     return f"{maximum} {minimum}"
# #Тест:
# print(high_and_low("1 2 3 4 5"))  # Вывод: "5 1"
# print(high_and_low("10 -5 20 3"))
# print(high_and_low("42"))




# ДОПОЛНИТЕЛЬНАЯ ЗАДАЧА 10: Invert values

def invert_values(numbers):
    result = []
    for i in numbers:
        invert = i * -1
        result.append(invert)
    return tuple(result)


# Тесты:
print(invert_values((1, 2, 3, 4, 5)))     # (-1, -2, -3, -4, -5)
print(invert_values((1, -2, 3, -4, 5)))   # (-1, 2, -3, 4, -5)
print(invert_values(()))                  # ()