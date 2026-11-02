class Solution:
    def topKFrequent(self, nums, k):
        count ={}

        for number in nums:
            if number in count:
                count[number] += 1
            else:
                count[number] = 1
        result = sorted(count, key=count.get, reverse=True)[:k]
        return result
