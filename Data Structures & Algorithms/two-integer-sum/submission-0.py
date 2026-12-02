# class Solution:
#     def twoSum(self, nums: List[int], target: int) -> List[int]:
#         a = []
#         for i in nums:
#             k = target - nums[i]
#             if k in nums:
#                 a.append(i)
#                 a.append(indexof(nums(k)))
#         return a

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}

        for i, num in enumerate(nums):
            needed = target - num

            if needed in seen:
                return [seen[needed], i]

            seen[num] = i

        return []

        # old_t =7

        # for

        # 0 3 7 check if 7-3 is 0: no
        # 1 4 7-3=4 check if 4-4 is 0: yes

        # list[0, 1]
        # if yes: return list

        # [3,8,4,6]

        # a = a.append(i)
        # if found a.apend(j)






        