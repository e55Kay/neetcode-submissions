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

            #k = 0
            while st and temp > st[-1][1]:
                #print(st)
                #k += 1
                popped = st.pop()
                result[popped[0]] = i - popped[0]
                #print(result)

            st.append((i,temp))

        return result
