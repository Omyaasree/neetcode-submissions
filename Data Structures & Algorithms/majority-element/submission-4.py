class Solution:
    def majorityElement(self, nums: List[int]) -> int:

        check = {}
        for i in nums:
            if i not in check:
                check[i] = 1
            else:
                check[i] += 1

        check = dict(sorted(check.items()))
        print(check)
        
        maxi = 0
        number = -1
        for key, value in check.items():
            if value > maxi:
                maxi = value
                number = key

        return number

            