class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        a = {}
        t = []
        for i in nums:
            if i not in a:
                a[i] = 1
            else:
                a[i] = a[i]+1
        a = sorted(a, key=a.get, reverse=True)

        for i in range(k):
            t.append(a[i])
            
            
            # # [1,1,2,3,3,4,4,4]
            # # {1:2, 2:1, 3:2, 4:3}
            # # {2:1, 3:2, 1:2, 4:3}

            # # [4,1] or [4, 3]



            # k =2

        return t

        # [1,1,2]

        # [1]

        # [1,2,2,2]

        # [2]

        # [1,1,2,2]

        # [1,2]

        # [1,2]

        # []


    #     [1,2] k=2

    #    [1,2]

        