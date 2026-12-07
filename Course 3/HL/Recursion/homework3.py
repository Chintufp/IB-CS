def T(n):
    if n == 0 or n == 1:
        return 1
    else:
        return T(n-1)+(n-1)*T(n-2)

print(T(10))

def U(n):
    if n ==0 or n==1:
        return 1
    else:
        k = 1
        curr = 1
        prev = 1
        while k < n:
            (curr, prev) = (curr+k*prev, curr)
            k+=1
    return curr

print(U(10))