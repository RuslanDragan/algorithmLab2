def quicksort_recursive(a, l, r):

    total_comparisons = 0
    total_assignments = 0
    total_recursive_calls = 1 # Рахуємо цей виклик

    if l < r:
        q, c1, a1 = partition_hoare_original(a, l, r)
        total_comparisons += c1
        total_assignments += a1
        
        # Рекурсивні виклики (l, q) та (q+1, r)
        c2, a2, r2 = quicksort_recursive(a, l, q)
        c3, a3, r3 = quicksort_recursive(a, q + 1, r)
        
        total_comparisons += c2 + c3
        total_assignments += a2 + a3
        total_recursive_calls += r2 + r3
        
        return total_comparisons, total_assignments, total_recursive_calls
    else:
        # Базовий випадок
        return 0, 0, 0

def partition_hoare_original(a, l, r):

    comparisons = 0
    assignments = 0
    
    pivot = a[l]
    assignments += 1
    
    i = l - 1
    j = r + 1
    assignments += 2
    
    while True:
        # Рухаємо індекс i вправо
        i += 1
        assignments += 1
        while a[i] < pivot:
            comparisons += 1
            i += 1
            assignments += 1
        comparisons += 1  # (останнє порівняння)

        # Рухаємо індекс j вліво
        j -= 1
        assignments += 1
        while a[j] > pivot:
            comparisons += 1
            j -= 1
            assignments += 1
        comparisons += 1  # (останнє порівняння)
        
        # --- (Оригінальна логіка з Лістингу 3) ---
        comparisons += 1 
        if i >= j:
            return j, comparisons, assignments
            
        # Цей обмін ніколи не виконується, коли i >= j
        a[i], a[j] = a[j], a[i]
        assignments += 3



# Блок для введення даних з клавіатури
input_str = input("Введіть елементи масиву через кому: ")
my_list_rec = [int(x.strip()) for x in input_str.split(',')]

print("\n--- РЕКУРСИВНЕ ШВИДКЕ СОРТУВАННЯ (за Лістингом 3) ---")
print(f"Оригінальний список: {my_list_rec}")

list_copy = my_list_rec.copy()

# Перший виклик функції
total_comps, total_assigs, total_calls = quicksort_recursive(list_copy, 0, len(list_copy) - 1)

print(f"Відсортований список: {list_copy}")
print(f"Загальна кількість порівнянь: {total_comps}")
print(f"Загальна кількість присвоювань: {total_assigs}")
print(f"Загальна кількість рекурсивних викликів: {total_calls}")
