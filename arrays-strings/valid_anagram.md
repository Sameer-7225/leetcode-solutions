# Valid Anagram

- **Difficulty:** Easy
- **LeetCode:** [Problem 242 - Valid Anagram](https://leetcode.com/problems/valid-anagram/)

## Problem description

Given two strings, determine whether the second string is an anagram of the first: it must contain exactly the same characters with the same frequencies.

## Approach and algorithm

Count the characters in each string and compare the resulting frequency maps. The `Counter` class handles counting and equality checks.

## Python solution overview

`Solution.isAnagram` returns whether `Counter(s)` equals `Counter(t)`. The examples cover rearranged letters and two empty strings.

## Complexity

- **Time:** O(n + m), where n and m are the string lengths.
- **Space:** O(k), where k is the number of distinct characters.

## Important edge cases

- Strings with different lengths or character counts are not anagrams.
- Two empty strings are anagrams.

## What I learned

Character-frequency maps provide a direct way to compare collections where order does not matter.
