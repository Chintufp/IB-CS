def f(n):
    if n == 0:
        return 1
    elif n == 1:
        return 2
    else:
        return 2 * f(n - 1) + f(n - 2) - 1


def g(n):
    if n == 0 :
        return 1
    elif n==1:
        return 2
    else:
        k = 1
        curr = 2
        prev = 1
        while k < n:
            k+=1
            (curr, prev)= (2 * curr + prev -1, curr)
    return curr


print(g(200))