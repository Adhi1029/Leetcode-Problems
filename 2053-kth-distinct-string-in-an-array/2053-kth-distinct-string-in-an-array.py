class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        um = {}
        for ch in arr:
            um[ch] = um.get(ch, 0) + 1
        for ch in arr:
            if um[ch] == 1:
                k -= 1
            if k == 0:
                return ch
        return ""