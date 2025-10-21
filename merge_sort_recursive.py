def merge_sort_recursive(arr):
    comparisons = 0
    assignments = 0
    # Рахуємо поточний виклик функції
    recursive_calls = 1 
    
    # Базовий випадок рекурсії
    if len(arr) <= 1:
        # Повертаємо 0 для порівнянь і присвоювань, та 1 для поточного виклику
        return arr, 0, 0, recursive_calls
        
    mid = len(arr) // 2
    assignments += 1 # Одне присвоєння для 'mid'

    # Рекурсивно ділимо масив на дві половини
    left_half, c1, a1, r1 = merge_sort_recursive(arr[:mid])
    right_half, c2, a2, r2 = merge_sort_recursive(arr[mid:])

    # Збираємо підраховані операції з рекурсивних викликів
    comparisons += c1 + c2
    assignments += a1 + a2
    recursive_calls += r1 + r2

    # Зливаємо відсортовані половини
    merged_arr, c_merge, a_merge = merge_recursive_helper(left_half, right_half)
    
    # Додаємо операції зі злиття
    comparisons += c_merge
    assignments += a_merge
    
    return merged_arr, comparisons, assignments, recursive_calls

def merge_recursive_helper(left, right):
    merged_arr = []
    comparisons = 0
    assignments = 0
    
    i = 0
    j = 0
    
    # Зливаємо елементи з обох масивів
    while i < len(left) and j < len(right):
        comparisons += 1 # Порівняння в if
        
        if left[i] <= right[j]:
            merged_arr.append(left[i])
            i += 1
        else:
            merged_arr.append(right[j])
            j += 1
            
        # Рахуємо 'append' як одне присвоєння
        assignments += 1 

    # Додаємо елементи, що залишилися
    while i < len(left):
        merged_arr.append(left[i])
        i += 1
        assignments += 1

    while j < len(right):
        merged_arr.append(right[j])
        j += 1
        assignments += 1
            
    return merged_arr, comparisons, assignments

# --- Приклад використання ---

# Блок для введення даних з клавіатури
input_str = input("Введіть елементи масиву через кому: ")
# Розділяємо рядок по комі і перетворюємо на числа
my_list_recursive = [int(x.strip()) for x in input_str.split(',')]


print("\n--- РЕКУРСИВНИЙ АЛГОРИТМ ---")
print(f"Оригінальний список: {my_list_recursive}")
# Використовуємо .copy() щоб зберегти оригінальний список
sorted_list_recursive, comps_recursive, assigs_recursive, calls_recursive = merge_sort_recursive(my_list_recursive.copy())
print(f"Відсортований список: {sorted_list_recursive}")
print(f"Загальна кількість порівнянь: {comps_recursive}")
print(f"Загальна кількість присвоювань: {assigs_recursive}")
print(f"Загальна кількість рекурсивних викликів: {calls_recursive}")
