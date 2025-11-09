import random
import time
from heapsort import heapsort
from random import randint

def quicksort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr)//2]
    left = [x for x in arr if x < pivot]
    mid = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quicksort(left) + mid + quicksort(right)

def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr)//2
        L = arr[:mid]
        R = arr[mid:]
        merge_sort(L)
        merge_sort(R)
        i = j = k = 0
        while i < len(L) and j < len(R):
            if L[i] < R[j]:
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            k += 1
        while i < len(L):
            arr[k] = L[i]
            i += 1
            k += 1
        while j < len(R):
            arr[k] = R[j]
            j += 1
            k += 1

def time_algorithm(fn, arr):
    data = list(arr)
    start = time.perf_counter()
    fn(data)
    end = time.perf_counter()
    return end - start

def main():
    sizes = [1000, 5000, 10000, 20000]
    print("n,Heapsort,Quicksort,MergeSort")
    for n in sizes:
        arr = [randint(0, 10**6) for _ in range(n)]
        t_heap = time_algorithm(heapsort, arr)
        t_quick = time_algorithm(lambda a: quicksort(a), arr)
        t_merge = time_algorithm(merge_sort, arr)
        print(f"{n},{t_heap:.6f},{t_quick:.6f},{t_merge:.6f}")

if __name__ == "__main__":
    main()