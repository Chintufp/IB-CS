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

lst = [3,7,9,-2,3,1]

quicksort(lst, 0, len(lst)-1)

print(lst)

'''
[3, 7, 9, -2, 3, 1]   pivot = 3
[3, 1, 9, -2, 3, 7]   swap 7 and 1
[3, 1, -2, 9, 3, 7]   swap 9 and -2
[-2, 1, 3, 9, 3, 7]   swap pivot 3 and -2 → 3 placed

[-2, 1]               pivot = -2
[-2, 1, 3, 9, 3, 7]   no swap → -2 placed, 1 placed

[9, 3, 7]             pivot = 9
[-2, 1, 3, 7, 3, 9]   swap pivot 9 and 7 → 9 placed

[7, 3]                pivot = 7
[-2, 1, 3, 3, 7, 9]   swap pivot 7 and 3 → 7 placed, 3 placed

[-2, 1, 3, 3, 7, 9]   sorted

'''


'''
2. 
you pick a pivot
then you move everything smaller than it to its left. and everything bigger to its right. and then place the pivot in the gap between them
the pivot is in its right position

then you do the same thing with the left and right sides of the pivot. 
you keep going on until there every "side" has one item or none,
and then all the pivots will be in their right place by the end of it
'''