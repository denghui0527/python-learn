# set会自动去重
# 集合(set)是一种无序的、不可重复的、可修改的数据容器
# 注意：列表、字符串、元组都是有序的，因此可以通过下标来访问，set是无序的，因此不能通过下标来访问
# 定义：空集合 set() / {"A","B"}
# 注意：定义空集合只能使用set()，不能使用{},{}定义的是空字典
from os import remove

s1 = {5,3,2,5,1,3}
print(s1)
print(type(s1))

# 定义空集合
s2 = set()
print(type(s2))

print("==================")
# 常用方法
# add()
s2.add(100)
s2.add(1)
s2.add(2)
print(s2)

# remove()
s2.remove(1)
print(s2)

# pop()
ret = s2.pop() # 随机删除
print(f"pop 返回{ret}")
print(s2)

# clear() 清空集合
s2.clear()
print(s2) # set()

# difference() 求差集，包含在第一个集合但是不包含在第二个集合的元素
s1 = {1,2,3}
s2 = {3,4,5,6}
s3 = s1.difference(s2)
print(s3)

# union()求两个集合的并集
s4 = s1.union(s2)
print(s4)

# intersection()求两个集合的交集
s5 = s1.intersection(s2)
print(s5)

