"""LeetCode 344: Reverse String."""


class Solution:
    def reverseString(self, s: list[str]) -> None:
        s.reverse()


def run_test(label: str, expected: list[str], values: list[str]) -> None:
    Solution().reverseString(values)
    passed = values == expected
    print(f"{label}: expected={expected}, actual={values} -> {'PASS' if passed else 'FAIL'}")
    if not passed:
        raise AssertionError(f"{label} failed")


if __name__ == "__main__":
    run_test("Normal case", ["o", "l", "l", "e", "h"], ["h", "e", "l", "l", "o"])
    run_test("Empty string", [], [])
