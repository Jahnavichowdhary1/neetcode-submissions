# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        if not head or not head.next:
            return

        # STEP 1: Find the middle
        slow = head
        fast = head

        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next

        # STEP 2: Split the list
        second = slow.next
        slow.next = None

        # STEP 3: Reverse the second half
        prev = None
        curr = second

        while curr:
            nextNode = curr.next
            curr.next = prev
            prev = curr
            curr = nextNode

        second = prev

        # STEP 4: Merge alternately
        first = head

        while second:
            first_next = first.next
            second_next = second.next

            first.next = second
            second.next = first_next

            first = first_next
            second = second_next