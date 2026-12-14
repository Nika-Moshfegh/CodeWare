def solve(n, k):
    min_sum = k * (k + 1) // 2
    if n < min_sum:
        return []

    max_g = n // min_sum
    
    for g in range(max_g, 0, -1):
        if n % g == 0:
            s = n // g
            if s >= min_sum:
                arr = [g * i for i in range(1, k)]
                last = g * (s - k * (k - 1) // 2)
                arr.append(last)
                return arr
    
    return []

# def solve(n,k):
#     maxGcd = 2*n // (k * (k+1))
#     for gcd in range(maxGcd, 0, -1):
#         last = n-gcd * k*(k-1)//2
#         if not last % gcd:
#             return [gcd*x if x != k else last for x in range(1,k+1)]
#     return []

print(
    solve(276,12)
)

 