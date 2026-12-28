# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy=ListNode(0)
        current=dummy
        carry=0
        while l1 or l2 or carry:
            temp1=l1.val if l1 else 0
            temp2=l2.val if l2 else 0
            total=temp1+temp2+carry
            current.next=ListNode(total%10)
            current=current.next
            carry=total//10
            if l1:
                l1=l1.next
            if l2:
                l2=l2.next
        return dummy.next
