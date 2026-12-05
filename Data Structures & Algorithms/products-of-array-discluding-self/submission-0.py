class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        leftlist = []
        rightlist = []
        first = 1
        for i in range(len(nums)):
            leftlist.append(first)
            first *= nums[i]
        k = nums[::-1]
        second = 1
        for i in range(len(k)):
            rightlist.append(second)
            second *= k[i]

        rightlist.reverse()
        output = []
        
        for i in range(len(nums)):
            output.append(leftlist[i]*rightlist[i])

        return output


        
        