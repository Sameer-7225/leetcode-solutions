"""LeetCode 1: Two Sum."""


class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for index, number in enumerate(nums):
            complement = target - number
            if complement in seen:
                return [seen[complement], index]
            seen[number] = index
        return []


def run_test(label: str, expected: list[int], actual: list[int]) -> None:
    passed = actual == expected
    print(f"{label}: expected={expected}, actual={actual} -> {'PASS' if passed else 'FAIL'}")
    if not passed:
        raise AssertionError(f"{label} failed")


if __name__ == "__main__":
    solution = Solution()
    run_test("Normal case", [0, 1], solution.twoSum([2, 7, 11, 15], 9))
    run_test("Duplicate values", [0, 1], solution.twoSum([3, 3], 6))
