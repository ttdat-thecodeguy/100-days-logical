# n! = n × (n-1)!, với 0! = 1

class Solution:
    def giaithua(self, n):
        if n == 0:
            return 1
        return n * self.giaithua(n-1)
s = Solution()

print(s.giaithua(3))