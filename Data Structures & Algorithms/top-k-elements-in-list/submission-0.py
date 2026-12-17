class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = defaultdict(int)
        for val in nums:
            res[val] += 1;
        
        arr = []
        for num, cnt in res.items():
            arr.append([cnt,num])
        
        arr.sort()

        fin = []
        while len(fin) < k:
            fin.append(arr.pop()[1])

        return fin
        