class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = defaultdict(list)

        for s in strs:
            c_freq = [0] * 26

            for c in s:
                c_freq[ord(c) - 97] += 1

            d[tuple(c_freq)].append(s)

        return list(d.values())