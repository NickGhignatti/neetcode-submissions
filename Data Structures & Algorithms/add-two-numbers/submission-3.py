# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        res = ListNode()
        cur = res

        reminder = 0
        multiplier = 1
        while l1 and l2:
            n1 = l1.val
            l1 = l1.next
            n2 = l2.val
            l2 = l2.next

            currentSum = n1 + n2 + reminder
            reminder = int(currentSum / 10)
            cur.next = ListNode(currentSum % 10)
            cur = cur.next

        while l1:
            currentSum = l1.val + reminder
            reminder = int(currentSum / 10)
            cur.next = ListNode(currentSum % 10)
            cur = cur.next
            l1 = l1.next
        
        while l2:
            currentSum = l2.val + reminder
            reminder = int(currentSum / 10)
            cur.next = ListNode(currentSum % 10)
            cur = cur.next
            l2 = l2.next
        
        if reminder > 0:
            cur.next = ListNode(reminder)

        return res.next