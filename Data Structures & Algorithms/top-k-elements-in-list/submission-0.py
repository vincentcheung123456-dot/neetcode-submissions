class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        output = []
        for num in nums:
            count[num] = count.get(num, 0) + 1
        while k != 0:
            output.append(max(count, key = count.get))
            count.pop(max(count,key = count.get))
            k -= 1
        return output

        