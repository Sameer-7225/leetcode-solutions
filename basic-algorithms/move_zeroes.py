"""LeetCode 283: Move Zeroes."""


class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        next_nonzero = 0
        for index, number in enumerate(nums):
            if number != 0:
                nums[next_nonzero], nums[index] = nums[index], nums[next_nonzero]
                next_nonzero += 1


def run_test(label: str, expected: list[int], values: list[int]) -> None:
    Solution().moveZeroes(values)
    passed = values == expected
    print(f"{label}: expected={expected}, actual={values} -> {'PASS' if passed else 'FAIL'}")
    if not passed:
        raise AssertionError(f"{label} failed")


if __name__ == "__main__":
    run_test("Zeros between values", [1, 3, 12, 0, 0], [0, 1, 0, 3, 12])
    run_test("All zeroes", [0, 0], [0, 0])
