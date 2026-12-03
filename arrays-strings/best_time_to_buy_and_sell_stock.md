# Best Time to Buy and Sell Stock

- **Difficulty:** Easy
- **LeetCode:** [Problem 121 - Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/)

## Problem description

Given a list of daily stock prices, choose one day to buy and a later day to sell. Return the maximum possible profit, or zero when no profitable transaction exists.

## Approach and algorithm

Scan prices from left to right. Keep the lowest price seen so far and the best profit found so far. At each price, calculate the profit from buying at that lowest price.

## Python solution overview

`Solution.maxProfit` tracks the minimum earlier price and updates the best profit in one pass. The local examples cover a profitable sequence and a decreasing sequence.

## Complexity

- **Time:** O(n), where n is the number of days.
- **Space:** O(1).

## Important edge cases

- If prices only decrease, the best profit is zero.
- The buy day must come before the sell day.

## What I learned

Maintaining a useful summary of earlier input can avoid checking every possible pair.
