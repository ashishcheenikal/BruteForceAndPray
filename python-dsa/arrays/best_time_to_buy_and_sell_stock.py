def best_time_to_buy_and_sell_stock(nums: list[int]) -> int:
    if not nums:
        return 0

    lowest = nums[0]
    max_profit = 0
    for fast in range(1, len(nums)):
        profit = nums[fast] - lowest
        max_profit = max(max_profit, profit)
        lowest = min(lowest, nums[fast])

    return max_profit


prices = [2, 4, 1]
print(best_time_to_buy_and_sell_stock(prices))
