# Move Zeroes

- **Difficulty:** Easy
- **LeetCode:** [Problem 283 - Move Zeroes](https://leetcode.com/problems/move-zeroes/)

## Problem description

Move every zero in an integer array to the end while keeping the relative order of non-zero values. Modify the input array in place.

## Approach and algorithm

Track the next position for a non-zero number. As each non-zero value is encountered, swap it into that position and advance the position. The relative order of non-zero values is preserved.

## Python solution overview

`Solution.moveZeroes` mutates the original list and returns no value. The local tests cover interspersed zeroes and an all-zero list.

## Complexity

- **Time:** O(n), where n is the array length.
- **Space:** O(1) auxiliary space.

## Important edge cases

- An all-zero list remains unchanged.
- A list with no zeroes remains unchanged.

## What I learned

An index can track the next valid destination while scanning an array once, avoiding a separate output list.
