"""LeetCode 242: Valid Anagram."""

from collections import Counter


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return Counter(s) == Counter(t)


def run_test(label: str, expected: bool, actual: bool) -> None:
    passed = actual == expected
    print(f"{label}: expected={expected}, actual={actual} -> {'PASS' if passed else 'FAIL'}")
    if not passed:
        raise AssertionError(f"{label} failed")


if __name__ == "__main__":
    solution = Solution()
    run_test("Rearranged letters", True, solution.isAnagram("anagram", "nagaram"))
    run_test("Both strings empty", True, solution.isAnagram("", ""))
