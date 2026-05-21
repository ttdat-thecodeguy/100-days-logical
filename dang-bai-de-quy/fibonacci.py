# F(n) = F(n-1) + F(n-2)
# F(0) = 0, F(1) = 1
# 👉 In ra số Fibonacci thứ n


class Solution:
    def fibbonacci(self, n) -> int:
        if n == 0:
            return 0
        if n == 1:
            return 1
        return self.fibbonacci(n - 1) + self.fibbonacci(n - 2)
        
s = Solution()

print(s.fibbonacci(0))
print(s.fibbonacci(1))
print(s.fibbonacci(2))
print(s.fibbonacci(20))