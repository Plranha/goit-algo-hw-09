import time

def find_coins_greedy(amount):
    coins = [50,25,10,5,2,1]
    result = {}
    
    for x in coins:
        if amount >= x:
            count = amount // x
            result[x] = count
            amount -= count * x
    return result

def find_min_coins(amount):
    coins = [50, 25, 10, 5, 2, 1]
    
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    
    coin_used = [0] * (amount + 1)
    
    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                coin_used[i] = coin  
    
    if dp[amount] == float('inf'):
        return {} 

    result = {}
    remaining = amount
    while remaining > 0:
        coin = coin_used[remaining]
        result[coin] = result.get(coin, 0) + 1
        remaining -= coin
    
    return result


import time

def compare_algorithms(amount):
    print(f"\nСума: {amount}")
    
    start = time.perf_counter()
    greedy = find_coins_greedy(amount)
    greedy_time = time.perf_counter() - start
    
    start = time.perf_counter()
    dynamic = find_min_coins(amount)
    dynamic_time = time.perf_counter() - start
    
    print(f"Жадібний: {greedy} ({greedy_time:.9f} сек)")  
    print(f"Динамічний: {dynamic} ({dynamic_time:.9f} сек)")
    print(f"Кількість монет: {sum(greedy.values())} vs {sum(dynamic.values())}")


if __name__ == "__main__":
    print("=" * 50)
    print("КАСОВИЙ АПАРАТ - ПОРІВНЯННЯ АЛГОРИТМІВ")
    print("=" * 50)
    
    test_amounts = [113, 27, 100, 58, 99, 1234, 5000]
    
    for amount in test_amounts:
        compare_algorithms(amount)
    
    print("\n" + "=" * 50)
    print("АНАЛІЗ:")
    print("=" * 50)
    print("1. Для суми 27:")
    print("   Жадібний: 25+2 (2 монети)")
    print("   Динамічний: 10+10+5+2 (4 монети) або 25+2?")



