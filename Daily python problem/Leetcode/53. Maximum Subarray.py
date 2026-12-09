class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        
        
        if 0<len(nums):
          max_sum=nums[0]
          sum_i =0
        
          for i in nums:
            sum_i=sum_i+i
              
            if sum_i >max_sum:
                max_sum=sum_i
            
            if sum_i <0:
                sum_i=0
                
              
              
        return max_sum    
