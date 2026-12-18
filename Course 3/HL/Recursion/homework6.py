def is_palindrome(lst):
    if len(lst) == 0 or len(lst) == 1:
        return True
    elif lst[0] == lst[-1]:
        return is_palindrome(lst[1:-1])
    else:
        return False


lst = [1, 2, 3, 2, 1]
print(is_palindrome(lst))
    