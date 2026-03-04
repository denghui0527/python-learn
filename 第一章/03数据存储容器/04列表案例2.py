# 合并两个列表并去重
s1 = [1,1,2,3,4,1,2,4,7]
s2 = [7,7,78,9,10]

# s_merge = []
#1.合并两个列表的三种方式
# #使用+
# s_merge = s1 + s2
# print(s_merge)

#使用解包，*列表 本质上是指针
#解包：解包是指讲列表这一类数据容器解开成独立的元素
#组包：将多个值合并到一个容器里
s_merge = [*s1,*s2]
print(s_merge)

# # 使用for + append方法
# for item in s2:
#     s1.append(item)
# print(s1)

new_list = []
# 2 去重使用in
# 判断一个元素是否存在与列表之中，使用in 语法: 元素 in 列表
for item in s_merge:
    if item not in new_list:
        new_list.append(item)
print(new_list)

# todo 可以使用双指针遍历