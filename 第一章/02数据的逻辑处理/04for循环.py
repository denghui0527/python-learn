# # # for 元素 in 待遍历集合：
# # #     循环语句
# # # else：# 可选
# # #    循环结束
# # str = input("请输入要遍历的字符串")
# # for c in str:
# #     c_type = type(c)
# #     print(f"c_type = {c_type},{c}")
#
# # 计算1-100之间的奇数之和 使用range生成指定规则的数字序列[0,end)
# for i in range(100):
#     print(i)
#
# for i in range(10,100):
#     print(i)
#
# for i in range(10,20,2):
#     print(i)

sum1 = 0
for i in range(1,101):
    if i % 2 != 0:
        sum1 += i
print(sum1)

sum1 = 0
# 使用步长进行简化，生成只有奇数的数字
for i in range(1,101,2):
    sum1 += i
print(sum1)

# 300-500之间 3的倍数的和
range(300,501)
