"""LeetCode 121: Best Time to Buy and Sell Stock."""


class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        lowest_price = float("inf")
        best_profit = 0

        for price in prices:
            lowest_price = min(lowest_price, price)
            best_profit = max(best_profit, price - lowest_price)

        return best_profit


def run_test(label: str, expected: int, actual: int) -> None:
    passed = actual == expected
    print(f"{label}: expected={expected}, actual={actual} -> {'PASS' if passed else 'FAIL'}")
    if not passed:
        raise AssertionError(f"{label} failed")


if __name__ == "__main__":
    solution = Solution()
    run_test("Buy before a later rise", 5, solution.maxProfit([7, 1, 5, 3, 6, 4]))
    run_test("Prices only decrease", 0, solution.maxProfit([7, 6, 4, 3, 1]))
