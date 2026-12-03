"""LeetCode 206: Reverse Linked List."""

from __future__ import annotations


class ListNode:
    def __init__(self, val: int = 0, next: ListNode | None = None):
        self.val = val
        self.next = next


class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        previous = None
        current = head

        while current is not None:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node

        return previous


def build_list(values: list[int]) -> ListNode | None:
    dummy = ListNode()
    tail = dummy
    for value in values:
        tail.next = ListNode(value)
        tail = tail.next
    return dummy.next


def list_values(head: ListNode | None) -> list[int]:
    values = []
    while head is not None:
        values.append(head.val)
        head = head.next
    return values


def run_test(label: str, expected: list[int], head: ListNode | None) -> None:
    actual = list_values(Solution().reverseList(head))
    passed = actual == expected
    print(f"{label}: expected={expected}, actual={actual} -> {'PASS' if passed else 'FAIL'}")
    if not passed:
        raise AssertionError(f"{label} failed")


if __name__ == "__main__":
    run_test("Three-node list", [3, 2, 1], build_list([1, 2, 3]))
    run_test("Empty list", [], build_list([]))
