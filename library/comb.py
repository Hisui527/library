MOD = 998244353
fact = [1]
inv_fact = [1]
max_n = 0


def init_comb(n):#nは必要とする組み合わせの最大の数（N+K-1など）
    global max_n, fact, inv_fact

    if n <= max_n:
        return

    fact = [1] * (n + 1)
    inv_fact = [1] * (n + 1)

    for i in range(1, n + 1):
        fact[i] = fact[i - 1] * i % MOD

    inv_fact[n] = pow(fact[n], MOD - 2, MOD)

    for i in range(n, 0, -1):
        inv_fact[i - 1] = inv_fact[i] * i % MOD

    max_n = n


def comb(n, r):
    if r < 0 or r > n:
        return 0
    if n > max_n:
        init_comb(n)
    return fact[n] * inv_fact[r] % MOD * inv_fact[n - r] % MOD