def max_profit(prices: list[int]) -> int:
    total_profit = 0

    for index in range(1, len(prices)):
        daily_profit = prices[index] - prices[index - 1]
        if daily_profit > 0:
            total_profit += daily_profit

    return total_profit


prices = [7, 1, 5, 3, 6, 4]
print(max_profit(prices))
prices = [7, 1, 5, 3, 6, 10]
print(max_profit(prices))
prices = [1, 2, 3, 4, 5]
print(max_profit(prices))
prices = []
print(max_profit(prices))
