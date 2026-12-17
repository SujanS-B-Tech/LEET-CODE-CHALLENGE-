class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        L = [1] * n
        for i in range(1, n):                               
            if i >= 2 and nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                L[i] = L[i - 1] + 1
            else:
                L[i] = 2
        R = [1] * n
        for i in range(n - 2, -1, -1):                           
            if i <= n - 3 and nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                R[i] = R[i + 1] + 1
            else:
                R[i] = 2
        best = max(L)                                      
        for i in range(n):                                    
            if i >= 1:
                best = max(best, L[i - 1] + 1)                  
            if i <= n - 2:
                best = max(best, R[i + 1] + 1)                  
            if 1 <= i <= n - 2 and (nums[i + 1] - nums[i - 1]) % 2 == 0:
                d = (nums[i + 1] - nums[i - 1]) // 2            
                left = L[i - 1] if i >= 2 and nums[i - 1] - nums[i - 2] == d else 1
                right = R[i + 1] if i <= n - 3 and nums[i + 2] - nums[i + 1] == d else 1
                best = max(best, left + 1 + right)             
        return min(best, n)                                 