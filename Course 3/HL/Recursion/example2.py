'''
S(n) = S(n-1) + n -> recursive definition
S(1) = 1
'''

def S(n):
    if n==1:
        return 1
    else: 
        return S(n-1) + n

print(S(10))
print(S(100))