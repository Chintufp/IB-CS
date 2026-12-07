def f(n):
    if n == 0:
        return 1
    elif n == 1:
        return 2
    else:
        return 2 * f(n - 1) + f(n - 2) - 1

def quicksort(a, lo, hi):
    if lo >= hi: return # base case

    pivot = a[lo] # 1st element as pivot value
    l = lo + 1
    h = hi
    while l < h:
        if a[l] > pivot and a[h] < pivot:
            (a[l], a[h]) = (a[h], a[l]) # swap
            l += 1
            h -= 1
        else:
            if a[l] <= pivot: l += 1
            if a[h] >= pivot: h -= 1

    if a[l] > pivot: l -= 1 # l might cross over

    (a[lo], a[l]) = (a[l], a[lo]) # place pivot
    quicksort(a, lo, l - 1) # lower part
    quicksort(a, l + 1, hi) # upper part

N = 3
bits = [0 for _ in range(N)]

for bits[0] in range(2):
    for bits[1] in range(2):
        for bits[2] in range(2):
            print(bits)
