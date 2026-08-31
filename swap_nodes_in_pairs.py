from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head: return head 
        if not head.next: return head 

        pre = ListNode()
        pre.next = head 
        ret = pre 

        slow = head 
        fast = head.next 
        while slow and fast:
            new_slow = fast.next 
            slow.next = new_slow 
            pre.next = fast
            fast.next = slow 
            pre = slow 
            slow = new_slow
            if slow: fast = slow.next

        
        return ret.next

if __name__ == '__main__':
    solution = Solution()

    nums = [1,2,3,4]
    pre = ListNode(nums[0])
    head = pre
    
    for i in range(1, len(nums)):
        next = ListNode(nums[i])
        pre.next = next
        pre = next

    # while head:
    #     print(head.val)
    #     head = head.next

    # target = 1
    new_head = solution.swapPairs(head)

    while new_head:
        print(new_head.val)
        new_head = new_head.next

