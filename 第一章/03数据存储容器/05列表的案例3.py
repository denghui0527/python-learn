# 学习列表推导式
s = []
for i in range(1,21,1):
    s.append(i**2) # 幂指数**
print(s)

# 方案二，使用列表推导式：列表推导式，就是按照一定的规则快速生成一个列表的方法
# 语法格式：[要插入的值 for i in 序列/列表 ]
num_list2 = [i**2 for i in range (1,21,1)]
print(num_list2)

s2 = []
for i in s:
    if i % 2 == 0:
        s2.append(i*i)
print(s2)

# 方案二：使用列表推导式
# 语法格式2：[要插入的值 for i in 序列/列表 if 条件]
new_list2 = [i**2 for i in num_list2 if i % 2 == 0]
print(new_list2)