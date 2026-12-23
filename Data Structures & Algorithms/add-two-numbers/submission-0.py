class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        carry = 0
        l3 = ListNode()
        p = l3

        while l1 or l2 or carry:
            a = l1.val if l1 else 0
            b = l2.val if l2 else 0

            n = a + b + carry

            carry = n // 10

            l3.next = ListNode(n % 10)
            l3 = l3.next

            if l1:
                l1 = l1.next

            if l2:
                l2 = l2.next

        return p.next