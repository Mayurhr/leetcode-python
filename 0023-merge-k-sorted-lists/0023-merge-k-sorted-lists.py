class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        vals = []
        for head in lists:
            while head:
                vals.append(head.val)
                head = head.next
        dummy = curr = ListNode(0)
        for v in sorted(vals):
            curr.next = ListNode(v)
            curr = curr.next
        return dummy.next