def bubble_sort(inner_arr):
    n = len(inner_arr)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j +1 ], arr[j]
    return arr


def selection_sort(inner_arr):
    n = len(arr)
    for i in range(n):
        min_inx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_inx]:
                min_inx = j
        arr[i], arr[min_inx] = arr[min_inx], arr[i]
    return inner_arr


def insertion_sort(inner_arr):
    for i in range(1, len(inner_arr)):
        key = arr[i]
        j = i -1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

import time
import random
def measure_time(sort_func, inner_arr):
    start_time = time.time()
    sort_func(list(inner_arr))
    end_time = time.time()
    return end_time - start_time
sizes = [100, 500, 1000, 2000, 5000, 10000]
bubble_times = []
insection_times = []
selection_times = []
for size in sizes:
    arr = [random.randint(0, 1000) for _ in range(size)]
    bubble_times.append(measure_time(bubble_sort, arr))
    selection_times.append(measure_time(selection_sort, arr))
    insection_times.append(measure_time(insertion_sort, arr))
