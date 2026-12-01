class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for n in nums:
            if n not in count:
                count[n] = 0;
            count[n] = count[n] + 1
        perechi = []
        for numar, frecventa in count.items():
            perechi.append((frecventa, numar))
        perechi.sort(reverse = True)
        rezultat = []
        for i in range(k):
            rezultat.append(perechi[i][1])
        return rezultat;
