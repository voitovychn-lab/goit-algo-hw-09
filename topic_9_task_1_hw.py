# Набір монет
COINS = [50, 25, 10, 5, 2, 1]


#  Жадібний алгоритм

def find_coins_greedy(amount):
    result = {}

    for coin in COINS:
        if amount >= coin:
            count = amount // coin
            result[coin] = count
            amount -= coin * count

    return result


#  Динамічне програмування

def find_min_coins(amount):
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0

    last_coin = [0] * (amount + 1)

    for i in range(1, amount + 1):
        for coin in COINS:
            if coin <= i and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                last_coin[i] = coin

    result = {}
    current = amount

    while current > 0:
        coin = last_coin[current]
        result[coin] = result.get(coin, 0) + 1
        current -= coin

    return result


# ТЕСТ
def main():
    amount = 113

    greedy_result = find_coins_greedy(amount)
    dp_result = find_min_coins(amount)

    print("Сума:", amount)
    print("Жадібний алгоритм:", greedy_result)
    print("Динамічне програмування:", dp_result)


if __name__ == "__main__":
    main()
