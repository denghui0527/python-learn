# while 通过条件表达式来控制是否要进行下一次循环
# for 本质是一种轮询遍历机制，对一批内容进行逐个处理
# count =10
# while count > 0:
#     print(f"count: {count} 人生苦短，我用python")
#     count -= 1
# else: # 可选
#     print("循环正常结束")

# 计算1-100之间的偶数的和
numbers = 100
sum_total = 0
# 遍历找偶数
while numbers > 0:
    if numbers % 2 == 0:
        sum_total += numbers
    numbers -= 1
else:
    print(sum_total)

# for
