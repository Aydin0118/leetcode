# leetcode

- k+=1 == k=k+1

- 哈希表解法(6.py)

  统计list出现的相同元素的次数，假设数字 k 在序列中出现的次数为 v，那么满足题目中所说的nums[i]=nums[j]=k(i<j) 的 (i,j) 的数量就是  sums=（v**2-v)//2；再把所有的相同元素相加即是答案

```python
class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        m = collections.Counter(nums)
        return sum(v * (v - 1) // 2 for k, v in m.items())
```

abs(v)与v的绝对值相等

s.lower()# type s : str  将大写字母转小写

math.isqrt()#返回int类型

math.sqrt()#浮点型
