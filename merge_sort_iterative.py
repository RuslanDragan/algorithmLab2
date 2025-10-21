def merge_sort_iterative(a):
    n = len(a)
    comparisons = 0
    assignments = 0
    i = 1
    while i < n:
        j = 0
        while j < n - i:
            left = j
            mid = j + i
            right = min(j + 2 * i, n)
            # Викликаємо допоміжну функцію merge, яка повертає підраховані
            # операції
            c, a_count = merge(a, left, mid, right)
            comparisons += c
            assignments += a_count
            j += 2 * i
        i *= 2
    return a, comparisons, assignments

def merge(a, left, mid, right):
    comparisons = 0
    assignments = 0
    n1 = mid - left
    n2 = right - mid
    
    # Створюємо тимчасові підмасиви
    L = a[left:mid]
    R = a[mid:right]
    assignments += n1 + n2
    
    it1 = 0
    it2 = 0
    k = left
    assignments += 2 # присвоєння it1, it2
    assignments += 1 # присвоєння k
    
    # Зливаємо елементи, порівнюючи їх
    while it1 < n1 and it2 < n2:
        comparisons += 1
        if L[it1] < R[it2]:
            a[k] = L[it1]
            it1 += 1
            assignments += 1
        else:
            a[k] = R[it2]
            it2 += 1
            assignments += 1
        k += 1
        assignments += 1
        
    # Копіюємо елементи, що залишилися з першого підмасиву
    while it1 < n1:
        a[k] = L[it1]
        it1 += 1
        k += 1
        assignments += 1
        
    # Копіюємо елементи, що залишилися з другого підмасиву
    while it2 < n2:
        a[k] = R[it2]
        it2 += 1
        k += 1
        assignments += 1
        
    return comparisons, assignments

# Блок для введення даних з клавіатури
input_str = input("Введіть елементи масиву через кому: ")
# Розділяємо рядок по комі і перетворюємо на числа
my_list_iterative = [int(x.strip()) for x in input_str.split(',')]

print("\n--- ІТЕРАТИВНИЙ АЛГОРИТМ ---")
print(f"Оригінальний список: {my_list_iterative}")
# Використовуємо .copy() щоб зберегти оригінальний список
sorted_list_iterative, comps_iterative, assigs_iterative = merge_sort_iterative(my_list_iterative.copy())
print(f"Відсортований список: {sorted_list_iterative}")
print(f"Кількість порівнянь: {comps_iterative}")
print(f"Кількість присвоювань: {assigs_iterative}")
