class Solution:
    def reorganizeString(self, s):
        counts = {}
        for c in s:
            counts[c] = counts.get(c, 0) + 1

        if max(counts.values()) > (len(s) + 1) // 2:
            return ""

        res = [""] * len(s)
        pos = 0
        for ch in sorted(counts, key=lambda x: counts[x], reverse=True):
            for _ in range(counts[ch]):
                if pos >= len(s):
                    pos = 1
                res[pos] = ch
                pos += 2
        return "".join(res)