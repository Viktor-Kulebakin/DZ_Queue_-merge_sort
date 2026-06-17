from collections import deque
import time

class Queue:    
    def __init__(self):
        self._items = deque()

    def enqueue(self, item):        
        self._items.append(item)

    def dequeue(self):        
        if self.is_empty():
            raise IndexError("dequeue from an empty queue")
        return self._items.popleft()

    def is_empty(self):        
        return len(self._items) == 0

    def size(self):        
        return len(self._items)


def simulate_task_processing(tasks, interactive=False):
    """  
        tasks: начальный список задач [(название, длительность), ...]
        interactive: если True, позволяет добавлять задачи во время симуляции
    """
    print("Начало симуляции обработки задач...\n")
    task_queue = Queue()
    processed_tasks = []  # для сбора статистики

    # Добавляем начальные задачи
    for task in tasks:
        task_queue.enqueue(task)

    current_time = 0
    task_counter = 1

    while not task_queue.is_empty() or interactive:
        # Если очередь пуста, но интерактивный режим — ждём новых задач
        if task_queue.is_empty():
            if not interactive:
                break
            print(f"Очередь пуста. Ожидание новых задач... (или введите 'stop' для завершения)")
            new_task_name = input("Введите название новой задачи: ")
            if new_task_name.lower() == 'stop':
                break
            try:
                new_duration = int(input("Введите длительность задачи (сек): "))
                task_queue.enqueue((new_task_name, new_duration))
                print(f"Задача '{new_task_name}' добавлена в очередь.\n")
                continue
            except ValueError:
                print("Некорректная длительность. Задача не добавлена.\n")
                continue

        # Обрабатываем следующую задачу
        task_name, task_duration = task_queue.dequeue()
        complet_time = current_time + task_duration

        print(f"[{task_counter}] Задача '{task_name}' (длительность: {task_duration} сек) "
              f"начата в {current_time} сек, завершена в {complet_time} сек.")

        # Имитация выполнения задачи (задержка для наглядности)
        if interactive:
            time.sleep(min(task_duration, 2))  # максимум 2 секунды задержки

        processed_tasks.append({
            'name': task_name,
            'duration': task_duration,
            'start_time': current_time,
            'completion_time': complet_time
        })

        current_time = complet_time
        task_counter += 1

        # В интерактивном режиме предлагаем добавить задачу после каждой обработки
        if interactive and not task_queue.is_empty():
            add_new = input("\nДобавить новую задачу? (yes/no): ")
            if add_new.lower() in ['yes', 'y']:
                new_name = input("Название задачи: ")
                try:
                    new_dur = int(input("Длительность (сек): "))
                    task_queue.enqueue((new_name, new_dur))
                    print(f"Задача '{new_name}' добавлена в очередь.\n")
                except ValueError:
                    print("Некорректная длительность.\n")

    print("\n" + "="*50)
    print("СИМУЛЯЦИЯ ЗАВЕРШЕНА")
    print("="*50)

    # Выводим статистику
    if processed_tasks:
        total_duration = sum(t['duration'] for t in processed_tasks)
        avg_duration = total_duration / len(processed_tasks)

        print(f"\nОБРАБОТАНО ЗАДАЧ: {len(processed_tasks)}")
        print(f"ОБЩЕЕ ВРЕМЯ ОБРАБОТКИ: {current_time} сек")
        print(f"СРЕДНЯЯ ДЛИТЕЛЬНОСТЬ ЗАДАЧИ: {avg_duration:.1f} сек")

        print("\nПОДРОБНАЯ СТАТИСТИКА:")
        for task in processed_tasks:
            print(f"- {task['name']}: {task['duration']} сек "
                  f"(старт: {task['start_time']}, завершение: {task['completion_time']})")
    else:
        print("Ни одной задачи не было обработано.")

# Пример использования
if __name__ == "__main__":
    # Начальный список задач
    initial_tasks = [
        ("Задача А", 3),
        ("Задача Б", 1),
        ("Задача В", 5),
        ("Задача Г", 2)
    ]

    print("Выберите режим симуляции:")
    print("1 - Автоматизированный (без взаимодействия)")
    print("2 - Интерактивный (с возможностью добавления задач)")

    choice = input("Ваш выбор (1 или 2): ")

    if choice == "2":
        simulate_task_processing(initial_tasks, interactive=True)
    else:
        simulate_task_processing(initial_tasks, interactive=False)
