"""LeetCode 14: Longest Common Prefix."""


class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if not strs:
            return ""

        prefix = strs[0]
        for word in strs[1:]:
            while not word.startswith(prefix):
                prefix = prefix[:-1]
                if not prefix:
                    return ""
        return prefix


def run_test(label: str, expected: str, actual: str) -> None:
    passed = actual == expected
    print(f"{label}: expected={expected!r}, actual={actual!r} -> {'PASS' if passed else 'FAIL'}")
    if not passed:
        raise AssertionError(f"{label} failed")


if __name__ == "__main__":
    solution = Solution()
    run_test(
        "Shared starting letters",
        "fl",
        solution.longestCommonPrefix(["flower", "flow", "flight"]),
    )
    run_test("Empty list", "", solution.longestCommonPrefix([]))
