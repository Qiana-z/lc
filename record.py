from collections import defaultdict
import heapq

### 排序
intervals = [(1, 3), (2, 4), (5, 7), (6, 8)]
intervals.sort(key=lambda x: x[0])  # 排序函数, 按照每个元组的第一个元素排序, 时间 nlogn

### 列表切片
nums = [1, 2, 3, 4, 5, 6, 7]
k = 3
new_left = nums[-k:]
new_right = nums[:-k]  # 注意切片右边界不包含
nums[:] = new_left + new_right  # 注意这里不是nums=..., 否则只是改了nums的引用, 而不是修改原列表
                                # 注意用+号连接两个列表

### %=
# %是取余运算，表示k除以n的余数
n = len(nums)
k %= n  # 等价于 k = k % n

### max(list)
# 时间复杂度 O(n)，空间复杂度 O(1)

# 默认dict
mp = defaultdict(int)  # 默认值为0
print(mp['key'])  # 输出0, 而不是KeyError

### heapq 堆
# 优先队列，最小值优先pop
x = [3, 1, 4, 1, 5, 9, 2, 6, 5]
heap = heapq.heapify(x)  # 将列表x转化为堆, 时间复杂度O(n)
heapq.heappush(heap, -1)  # 添加元素
a = heapq.heappop(heap)  # 弹出并返回最小值