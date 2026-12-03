# Reverse String

- **Difficulty:** Easy
- **LeetCode:** [Problem 344 - Reverse String](https://leetcode.com/problems/reverse-string/)

## Problem description

Reverse an array of characters in place. The method must modify the input list and return no value.

## Approach and algorithm

Use Python's in-place list `reverse()` method. It reverses the existing list without creating a second list.

## Python solution overview

`Solution.reverseString` mutates `s` and implicitly returns `None`, as required by LeetCode. The local runner displays the mutated list for a normal input and an empty-list edge case.

## Complexity

- **Time:** O(n), where n is the number of characters.
- **Space:** O(1) auxiliary space.

## Important edge cases

- An empty list remains empty.
- A one-character list is unchanged.

## What I learned

Some array problems require in-place mutation instead of returning a new value.
