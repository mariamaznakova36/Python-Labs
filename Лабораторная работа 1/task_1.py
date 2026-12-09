numbers = [2, -93, -2, 8, None, -44, -1, -85, -14, 90,
           -22, -90, -100, -8, 38, -92, -45, 67, 53, 25]

# Список чисел без пропущенного элемента
known_numbers = numbers[:4] + numbers[5:]
numbers[4] = sum(known_numbers) / len(known_numbers)

print("Измененный список:", numbers)
