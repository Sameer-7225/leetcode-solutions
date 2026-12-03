"""LeetCode 704: Binary Search."""


class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left <= right:
            middle = (left + right) // 2
            if nums[middle] == target:
                return middle
            if nums[middle] < target:
                left = middle + 1
            else:
                right = middle - 1

        return -1


def run_test(label: str, expected: int, actual: int) -> None:
    passed = actual == expected
    print(f"{label}: expected={expected}, actual={actual} -> {'PASS' if passed else 'FAIL'}")
    if not passed:
        raise AssertionError(f"{label} failed")


if __name__ == "__main__":
    solution = Solution()
    run_test("Target found", 4, solution.search([-1, 0, 3, 5, 9, 12], 9))
    run_test("Target missing", -1, solution.search([-1, 0, 3, 5, 9, 12], 2))
