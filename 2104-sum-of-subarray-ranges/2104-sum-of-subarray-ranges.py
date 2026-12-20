class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        stack=[]
        n=len(nums)
        max_sum=0
        min_sum=0
        for i in range(n+1):
            while stack and (i==n or nums[stack[-1]] <= nums[i]):
                mid = stack.pop()
                left=stack[-1] if stack else -1
                max_sum += (i-mid)*(mid-left)*nums[mid]
            stack.append(i)
        stack.pop()
        for i in range(n+1):
            while stack and (i==n or nums[stack[-1]] >= nums[i]):
                mid = stack.pop()
                left=stack[-1] if stack else -1
                min_sum += (i-mid)*(mid-left)*nums[mid]
            stack.append(i)
        return max_sum - min_sum