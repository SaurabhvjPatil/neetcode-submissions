class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        new = sorted(nums)

        for i in range(len(new) - 1):
            if new[i] == new[i + 1]:
                return True

        return False


