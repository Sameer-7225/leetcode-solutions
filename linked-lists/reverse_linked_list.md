# Reverse Linked List

- **Difficulty:** Easy
- **LeetCode:** [Problem 206 - Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/)
- **Assignment category:** Bonus

## Problem description

Given the head of a singly linked list, reverse the list and return the new head.

## Approach and algorithm

Walk through the list while keeping `previous`, `current`, and the saved `next_node`. Redirect each node's `next` pointer to `previous`, then advance. When the original list ends, `previous` is the new head.

## Python solution overview

`Solution.reverseList` uses the conventional LeetCode `ListNode` shape. The local runner includes small helpers to build and display linked lists; it tests a three-node list and an empty list.

## Complexity

- **Time:** O(n), where n is the number of nodes.
- **Space:** O(1) auxiliary space.

## Important edge cases

- An empty list returns `None`.
- A one-node list is already reversed.

## What I learned

Linked-list reversal can be done in place by saving the next node before changing each pointer.
