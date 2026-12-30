class Solution:

    def encode(self, strs: List[str]) -> str:
        coded_strs = []
        for s in strs:
            coded_strs.append(f"{len(s)}#{s}")

        return "".join(coded_strs)

    def decode(self, s: str) -> List[str]:
        n = len(s)
        i = 0

        strs = []

        while i < n:
            slen = ""
            while s[i] != "#":
                slen += s[i]
                i += 1

            slen = int(slen)
            i += 1

            strs.append(s[i:i + slen])
            i += slen

        return strs

