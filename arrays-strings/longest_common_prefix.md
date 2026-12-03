# Longest Common Prefix

- **Difficulty:** Easy
- **LeetCode:** [Problem 14 - Longest Common Prefix](https://leetcode.com/problems/longest-common-prefix/)

## Problem description

Given a list of strings, return the longest prefix shared by every string. Return an empty string when no common prefix exists.

## Approach and algorithm

Start with the first string as the candidate prefix. For each remaining string, shorten the candidate from the end until that string starts with it. If the candidate becomes empty, no non-empty prefix is shared.

## Python solution overview

`Solution.longestCommonPrefix` handles an empty input list and progressively narrows the candidate. The local examples cover a shared prefix and an empty list.

## Complexity

- **Time:** O(S), where S is the total number of characters examined across the strings.
- **Space:** O(1) auxiliary space, excluding the returned string.

## Important edge cases

- An empty input list returns `""`.
- If one string is empty or the first characters differ, the answer is `""`.

## What I learned

Keeping a candidate answer and narrowing it as constraints are checked can simplify string comparisons.
