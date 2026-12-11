class Solution:
    def xorOperation(self, n: int, start: int) -> int:
        nums=[0]*n
        for i in range(n):

            nums[i]=start+i*2
        for i in range(1,n):
            nums[0]^=nums[i]
        return nums[0]
        

if __name__ =='__main__':
    s=Solution()
    print(s.xorOperation(5,0))