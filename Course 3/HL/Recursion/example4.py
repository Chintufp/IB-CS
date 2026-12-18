'''
search for key in lst (sequential search)
1. base cases
    - return False if lst is empty
    - return True if first elememnt = key
2. recursion towards base cases
    continue searching for key in lst[1:] (dropped first element)

'''

'''
Binary search
search for key in sorted lst (increasing order)
1. base cases
    - return False if lst is empty
    - return True if middle element = key

2. recursion towards base cases
    - compare the key with the middle element
    if key < middle
        - continue searching in the lower half
    else:
        - continue seraching in the upper halve
        
'''