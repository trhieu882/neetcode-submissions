class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dict = {}
        count = []
        res = []

        for i in nums:
            dict[i] = dict.get(i, 0) + 1

        for value in dict.values():
            count.append(value)

        count.sort()

        for i in range(k):
            for k, v in dict.items():
                if v == count[-i-1] and k not in res:
                    res.append(k)

        return res
                