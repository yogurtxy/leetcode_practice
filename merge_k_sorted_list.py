# Definition for singly-linked list.
from typing import List, Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if len(lists) <= 0: return None
        if len(lists) == 1:
            return lists[0]
        right = len(lists)
        left = 0
        mid = (left + right) // 2
        left_list = self.mergeKLists(lists[left: mid])
        right_list = self.mergeKLists(lists[mid: right])
        # while left_list:
        #     print(f"left_list: {left_list.val}")
        #     left_list = left_list.next
        # while right_list:
        #     print(f"right_list: {right_list.val}")
        #     right_list = right_list.next
        res = self.merge(left_list, right_list)

        return res 
    
    def merge(self, left_node, right_node):

        pre_node = ListNode(0)
        res = pre_node
        while left_node and right_node:
            left_val = left_node.val 
            right_val = right_node.val 
            print(f"left_val: {left_val}, right_val: {right_val}")
            if left_val <= right_val:
                pre_node.next = left_node
                left_node = left_node.next 
            else:
                pre_node.next = right_node
                right_node = right_node.next
            pre_node = pre_node.next 
        
        if left_node: pre_node.next = left_node
        if right_node: pre_node.next = right_node
    
        return res.next
        
if __name__ == "__main__":
    s = Solution()
    l1 = ListNode(1)
    l1.next = ListNode(4)
    l1.next.next = ListNode(5)

    l2 = ListNode(1)
    l2.next = ListNode(3)
    l2.next.next = ListNode(4)

    l3 = ListNode(2)
    l3.next = ListNode(6)

    res = s.mergeKLists([l1, l2, l3])
    while res:
        print(res.val)
        res = res.next