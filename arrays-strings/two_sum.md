# Two Sum

- **Difficulty:** Easy
- **LeetCode:** [Problem 1 - Two Sum](https://leetcode.com/problems/two-sum/)

## Problem description

Given an integer array `nums` and an integer `target`, return the indices of two different numbers whose sum is `target`. The problem guarantees exactly one solution.

## Approach and algorithm

Scan the array once while storing each visited number and its index in a dictionary. For each number, compute `target - number`. If that complement is already in the dictionary, those two indices are the answer; otherwise, store the current number and index.

## Python solution overview

The `Solution.twoSum` method uses a dictionary for constant-average-time complement lookup. The file's main block runs a normal example and a duplicate-values edge case and prints expected and actual results. Only the `Solution` class is needed for LeetCode.

## Complexity

- **Time:** O(n), where n is the array length.
- **Space:** O(n) for the dictionary.

## Important edge cases

- The matching numbers can be equal, but their indices must differ (for example, `[3, 3]`).
- The answer may use the first or last element.

## What I learned

A dictionary can reduce a nested pair search from quadratic time to a single pass by remembering previously seen values.
