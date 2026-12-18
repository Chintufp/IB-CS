def seq(key, lst):
    if len(lst) == 0: return False
    if key == lst[0]: return True
    return seq(key, lst[1:])

lst = [42, 7, 19, 88, 3, 56, 21, 64, 15, 90]
key = 56

print(seq(key, lst))