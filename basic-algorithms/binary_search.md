# Binary Search

- **Difficulty:** Easy
- **LeetCode:** [Problem 704 - Binary Search](https://leetcode.com/problems/binary-search/)

## Problem description

Given a sorted array of distinct integers and a target, return the target's index. Return `-1` if it is not present.

## Approach and algorithm

Maintain inclusive left and right bounds. Check the middle element; if it is too small, discard the left half, and if it is too large, discard the right half. Stop when the target is found or the bounds cross.

## Python solution overview

`Solution.search` uses an iterative binary search and returns either the matching index or `-1`. The local tests cover a found value and a missing value.

## Complexity

- **Time:** O(log n), where n is the array length.
- **Space:** O(1).

## Important edge cases

- An empty array returns `-1`.
- A target outside the array's range returns `-1`.

## What I learned

Sorted input allows each comparison to eliminate half of the remaining search range.
