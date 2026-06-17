import time
import random
import matplotlib.pyplot as plt

def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        left_half = arr[:mid]
        right_half = arr[mid:]
        merge_sort(left_half)
        merge_sort(right_half)
        i = j = k = 0
        while i < len(left_half) and j < len(right_half):
            if left_half[i] < right_half[j]:
                arr[k] = left_half[i]
                i += 1
            else:
                arr[k] = right_half[j]
                j += 1
                k += 1
        while i < len(left_half):
            arr[k] = left_half[i]
            i += 1
            k += 1
        while j < len(right_half):
            arr[k] = right_half[j]
            j += 1
            k += 1

def bubble_sort(input_list):  
    sorted_list = input_list.copy()
    n = len(sorted_list)
    for i in range(n - 1):
        swapped = False        
        for j in range(0, n - i - 1):
            if sorted_list[j] > sorted_list[j + 1]:                
                sorted_list[j], sorted_list[j + 1] = sorted_list[j + 1], sorted_list[j]
                swapped = True        
        if not swapped:
            break
    return sorted_list

sizes = [10, 100, 1000] # Длины списков для анализа
merge_times = []
bubble_times = []
for size in sizes:
    # Генерируем случайный список для каждого размера
    data = [random.randint(0, 10000) for _ in range(size)]

     # Измеряем время для  сортировки слиянием
    start_time = time.time()
    merge_sort(data)
    merge_times.append(time.time() - start_time)

    # Измеряем время для сортировки вставками
    start_time = time.time()
    bubble_sort(data)
    bubble_times.append(time.time() - start_time) 

print("Результаты замеров времени:")
for i, size in enumerate(sizes):
    print(f"Размер {size}: сортировка слиянием = {merge_times[i]:.6f}, пузырьковая = {bubble_times[i]:.6f}")  

# --- график результатов ---
plt.figure(figsize=(10, 7))
plt.plot(sizes, merge_times, marker='o', label='Сортировка слиянием (Merge Sort)')
plt.plot(sizes, bubble_times, marker='o', label='Пузырьковая сортировка (Bubble Sort)')
plt.xlabel('Размер списка (n)')
plt.ylabel('Время выполнения (секунды)')
plt.title('Сравнение времени выполнения алгоритмов сортировки')
plt.legend()
plt.grid(True,alpha=0.3)
fig = plt.gcf()
text_str = """
Сложность алгоритмов:
*   **Сортировка слиянием:**
    *   Лучшая/Средняя/Худдшая: O(n log n)
    *   
*   **Пузырьковая сортировка:**
    *   Лучшая : O(n)
    *   Средняя/Худшая: O(n²)
    * Может быть оправдан для очень
    * маленьких массивов (до 10–15 элементов)
"""
plt.text(100, 0.040, text_str, 
         fontsize=11, family='monospace', 
         ha='left', va='top',
         bbox=dict(boxstyle='round,pad=0.5', facecolor='lightyellow', edgecolor='gray', alpha=0.8))
plt.xlim(0, max(sizes)*1.1) 
plt.show()