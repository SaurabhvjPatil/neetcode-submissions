
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        if not nums:
            return 0

        k = set(nums)
        new_nums = list(k)
        new_nums.sort()

        first = new_nums[0]
        count = 0
        a = {}
        default = 0

        for i in range(1, len(new_nums)):

            if new_nums[i] - first == 1:
                count += 1
            else:
                a[default] = count + 1
                default += 1
                count = 0

            first = new_nums[i]

        a[default] = count + 1

        sorted_a = sorted(a.values(), reverse=True)

        return sorted_a[0]




        # DRY_RUN
            # new_nums = [2,3,4,5,10,20,21,22]
            # count = 3,4

            # new_nums = [2,3,4,5,10,20]

            # i=1
            # first = 2
            # nums[i] = 3
            # count = 1
            # first = 3

            # i = 2
            # first = 3
            # num[i] = 4
            # count = 2
            # first = 4

            # i = 3
            # first = 4
            # num[i] = 5
            # count = 3
            # first = 5

            # i = 4
            # first = 5
            # num[i] = 10
            # a = {0:3}
            # default = 1
            # count = 0
            # first = 10

            # i = 5
            # first = 10
            # num[i] = 20
            # a = {0:3, 1:1}