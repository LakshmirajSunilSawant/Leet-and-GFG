class Solution(object):
    def countPairs(self, nums, d):
        n = len(nums)
        ds = [0] * n
        for l, m in enumerate(nums):
            s = 0
            while m:
                s += m % 10
                m //= 10
            ds[l] = s

        count = [0]*82
        ans = 0
        for j in range(d,n):
            count[ds[j - d]] += 1
            ans += count[ds[j]]
        return ans
                