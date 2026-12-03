"""LeetCode 20: Valid Parentheses."""


class Solution:
    def isValid(self, s: str) -> bool:
        opening_for = {")": "(", "]": "[", "}": "{"}
        stack = []

        for character in s:
            if character in opening_for:
                if not stack or stack.pop() != opening_for[character]:
                    return False
            else:
                stack.append(character)

        return not stack


def run_test(label: str, expected: bool, actual: bool) -> None:
    passed = actual == expected
    print(f"{label}: expected={expected}, actual={actual} -> {'PASS' if passed else 'FAIL'}")
    if not passed:
        raise AssertionError(f"{label} failed")


if __name__ == "__main__":
    solution = Solution()
    run_test("Nested matching brackets", True, solution.isValid("([]{})"))
    run_test("Closing bracket without opener", False, solution.isValid(")"))
