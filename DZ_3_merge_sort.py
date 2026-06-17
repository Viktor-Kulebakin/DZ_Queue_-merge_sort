import random
def merge_sort(arr):  
    if len(arr) <= 1:
        return arr    
    mid = len(arr) // 2
    left_half = merge_sort(arr[:mid])
    right_half = merge_sort(arr[mid:])

    # Сливаем отсортированные половины
    return merge(left_half, right_half)

def merge(left, right):   
    result = [] 
    i = j = 0  # Индексы для левого и правого массивов

    # Сравниваем элементы из обоих массивов и добавляем меньший
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    # Добавляем оставшиеся элементы из левого массива (если есть)
    while i < len(left):
        result.append(left[i])
        i += 1
    # Добавляем оставшиеся элементы из правого массива (если есть)
    while j < len(right):
        result.append(right[j])
        j += 1

    return result

unsorted_array = []
for i in range(10):
    unsorted_array.append(random.randint(1,100))

print("Исходный массив:", unsorted_array)
sorted_array = merge_sort(unsorted_array)
print("Отсортированный массив:", sorted_array)