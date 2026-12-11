class Solution:
    def sum(self, num1: int, num2: int) -> int:
       
        return num1+num2
    
if __name__ =='__main__':
    s=Solution()
    c=int(input('input num1'))
    c1=int(input('input num2'))

    print(type(c))
    print(type(c1))
    a=s.sum(c,c1)
    print(a)
