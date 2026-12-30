from collections import Counter

class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        for letter, count in Counter(arr).items():
            if count == 1:
                k -= 1
                if k == 0:
                    return letter
        return ""