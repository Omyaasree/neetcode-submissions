class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:

        check = []
        for i in nums :
            if i != val:
                check.append(i)

        count = len(check)

        for i in range(len(check)):
            nums[i] = check[i]
            
        return count