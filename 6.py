class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        lo=len(nums)
        
        k=0
        for i in range(lo-1):
            for j in range(i+1,lo):
                if nums[i]==nums[j]:
                    k+=1
        return k
if __name__ =="__main__":
    s=Solution()
    
    print(    s.numIdenticalPairs([1,2,3,1,1,3])
)        



        