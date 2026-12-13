class Solution:
    def countGoodTriplets(self, arr: List[int], a: int, b: int, c: int) -> int:
        l=len(arr)
        v=0
        for i in range(l):
            for j in range(i+1,l):
                for k in range(j+1,l):
                    if abs(arr[i]-arr[j])<=a and abs(arr[j]-arr[k])<=b and abs(arr[i]-arr[k])<=c:
                        v=v+1
        return v

            
if __name__ =="__main__":
    s=Solution()
    ar=[3,0,1,1,9,7]
    a=7
    b=2
    c=3
    t=s.countGoodTriplets(ar,a,b,c)
    print(t)