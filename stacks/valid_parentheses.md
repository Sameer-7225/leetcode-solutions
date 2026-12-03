# Valid Parentheses

- **Difficulty:** Easy
- **LeetCode:** [Problem 20 - Valid Parentheses](https://leetcode.com/problems/valid-parentheses/)

## Problem description

Determine whether a string containing parentheses, square brackets, and curly braces is valid. Every closing bracket must match the most recent unmatched opening bracket, and all brackets must be closed.

## Approach and algorithm

Push opening brackets onto a stack. For each closing bracket, check that the stack is non-empty and its top is the corresponding opening bracket; otherwise return `False`. At the end, the string is valid only if the stack is empty.

## Python solution overview

`Solution.isValid` maps closing brackets to their matching opening bracket and uses a list as a stack. Local examples cover nested matching brackets and an unmatched closer.

## Complexity

- **Time:** O(n), where n is the string length.
- **Space:** O(n) in the worst case for the stack.

## Important edge cases

- A closing bracket with no opening bracket is invalid.
- An unclosed opening bracket leaves the stack non-empty.
- The empty string is valid.

## What I learned

A stack naturally models the last-in, first-out order required for matching nested brackets.
