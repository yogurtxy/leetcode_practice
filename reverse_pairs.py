from typing import List
class Solution:
    def __init__(self):
        self.ret = 0
    def reversePairs(self, record: List[int]) -> int:
        ret = 0
        left = 0 
        right = len(record)

        record = self.merge_sort(record)

        return self.ret 
    
    def merge_sort(self, record):
        print(len(record), record)
        if len(record) <= 1:
            return record
        left = 0 
        right = len(record)
        mid = (left + right) // 2
        left_part = self.merge_sort(record[left:mid])
        right_part = self.merge_sort(record[mid:right])
        record = self.merge(left_part, right_part)

        return record
    
    def merge(self, left_part, right_part):

        n1 = len(left_part)
        n2 = len(right_part)

        i = 0
        j = 0 
        record = []
        while i < n1 and j < n2:
            if left_part[i] <= right_part[j]:
                record.append(left_part[i])
                i += 1
            else:
                record.append(right_part[j])
                j += 1
                self.ret =self.ret + (n1 - i)
        
        while i < n1:
            record.append(left_part[i])
            i += 1 
        while j < n2:
            record.append(right_part[j])
            j += 1 
        
        return record
    
if __name__ == "__main__":
    s = Solution()
    record = [7,5,6,4]
    print(s.reversePairs(record=record))