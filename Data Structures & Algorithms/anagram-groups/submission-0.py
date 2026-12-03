class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        a = {}

        for ana in strs:
            var = ''.join(sorted(ana))

            # 'act'
            # 'a','c','t'
            # sorting will start here
            # 'a','c','t'
            # ''.join will convert it to one string
            # returns 'act'

            if var not in a:
                a[var] = []

            a[var].append(ana)

        return list(a.values())



# class Solution:
#     def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
#         b = []
#         for ana in strs:
#             t = List(ana).sorted
#             strs.remove(ana)
#             for nextana in strs:
#                 k = List(nextana).sorted
#                 a = []
#                 if k==t:
#                     a.append(ana)
#                     a.append(nextana)
#                 else:
#                     b.append(List(nextana))
#                     b.append(List(ana))
                
#                 strs.remove(nextana)
#         return b
                    



# Valid anagram
#         act sort
#         cat sort
#         comparison

# Time complexity
# n n-1 iteration 1
# n-1 n-2 iteration 2
# n-4 n-5 iteration 3
# n^2
# n logn average case
# n^2 worst
# n best case*1


        