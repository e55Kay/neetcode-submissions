class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = Counter(nums)
        freq = [[] for _ in range(len(nums))]

        for key in counter:
            freq[counter[key] - 1].append(key)

        topK = []

        for i in range(len(freq) - 1, -1, -1):
            if k == len(topK):
                break

            topK.extend(freq[i])
            #k -= len(freq[i])
            #print(topK, k)
            
        return topK