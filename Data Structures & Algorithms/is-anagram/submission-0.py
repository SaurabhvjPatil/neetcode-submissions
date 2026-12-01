class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        a = []
        b = []

        for c in s:
            a.append(c)

        for c in t:
            b.append(c)

        a = sorted(a)
        b = sorted(b)

        if len(a) != len(b):
            return False
        else:
            for c in range(len(a)):
                if a[c] != b[c]:
                    return False

            return True