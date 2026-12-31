class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        st = []
        n = len(temperatures)
        result = [0] * n

        for i in range(n):
            temp = temperatures[i]
            
            if not st or st[-1][1] >= temp:
                st.append((i,temp))
                continue

            while st and temp > st[-1][1]:
                popped = st.pop()
                result[popped[0]] = i - popped[0]

            st.append((i,temp))

        return result
