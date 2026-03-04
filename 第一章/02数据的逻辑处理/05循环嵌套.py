# # for循环嵌套
# # 打印一个长度为m，宽度为n的长方形，本质上是一个二维数组
# m = int(input("长方形的长度m："))
# n = int(input("长方形的宽度n："))
# for i in range(n): # 打印每一条宽度有多长
#     for j in range(m):
#         # print("*") print默认自带换行
#         print("*",end="  ")
#     print()

# 打印9*9乘法表

for i in range(1,10):
    # print(i)
    for j in range(1,i+1): # start==end 无法获得end
        # print(j,end=" ")
        print(f"{j}*{i} = {i*j}",end="  ")
    print()
x = range(1,2)
print(x)
for i in range(1,1):
    print(type(i))