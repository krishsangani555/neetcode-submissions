class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = {}
        buckets = [[] for i in range(len(nums) + 1)]
        output = []


        for i in range(len(nums)):
            seen[nums[i]] = 1 + seen.get(nums[i], 0)

        for num, count in seen.items():
            buckets[count].append(num)

        for i in range(len(buckets) - 1, 0, -1):

            for num in buckets[i]:
                output.append(num)
            
            if len(output) == k:
                return output

        