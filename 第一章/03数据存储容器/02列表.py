# list 使用来定义[]
# 可以存储不同类型的元素
# 元素有序，可以重复，可以修改
# 每个元素有索引下标：正向索引从0开始，反向索引从-1开始
# python把可以通过索引访问的容器类型称之为序列
s = [56,"nihao",True]
print(type(s))

# 访问列表元素 通过下标访问：查看/修改
# 删除使用del 不能越界
print(s[0])
print(s[-1])
len_s= len(s)
print(f"s的长度{len_s}")
s[0] = 99
# for item in s:
#     print(item)
print(s)
# s[10] = 111 越界
del s[0] # 删除
print(s)

# 列表-切片，切片是指截取操作数据的一部分，序列（列表，字符串，元组）都支持切片
#切片语法：序列数据[start开始索引(default 0):end结束索引(default len(list)-1):step步长(default 1)]
#截取的结果左闭右开，可以采用正向索引，也可以采用方向索引
s2 = ["A",'B','C','D','E','F','G']
print(s2[0:5:1])# ['A', 'B', 'C', 'D', 'E']
print(type(s2[:5]))
print(s2[0:5:2])# ['A', 'C', 'E']

print(s2[0:-2])

# python 一切皆为对象，常见的数据类型也是对象
# 列表的常见方法是指这种数据类型 内置 的常见功能（添加元素，删除元素，排序等）
# append() 末尾追加 insert()在指定的索引之前插入元素 remove()删除列表里第一个匹配到的值
# pop() 删除列表中指定索引位置的元素(如果未指定索引，默认删除最后一个)
# sort() 对列表序列进行排序(列表元素的数据类型一致，才可以进行排序)
# reverse() 反转元素
s3 = [56,90,88,65,90,100,209,72,145]

s3.append(101)
print(s3)
# insert 在指定的索引之前插入元素
the_index = s3.index(100)
print(the_index)
s3.insert(the_index,99)
print(s3)

s3.remove(90)
print(s3)

s3.pop(0)
print(s3)
s3.pop()
print(s3)

# sort排序 默认升序
s3.sort()
print(s3)
s3.reverse()
print(s3)