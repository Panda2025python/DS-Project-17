def waysdividechange(n, coin=0):
    coins = [500, 100, 10, 5, 1]
    if n == 0:
        return 1
    if n < 0 or coin >= len(coins):
        return 0
    use = waysdividechange(n - coins[coin], coin)
    skip = waysdividechange(n, coin + 1)
    return use + skip

n = int(input("How much money"))
print(waysdividechange(n))