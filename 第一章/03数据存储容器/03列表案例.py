print("帮你统计10个数字的avg,max,min\n请输入10个数字:\n")
s = []
for i in range(10):
    s.append(int(input(f"第{i+1}个数字:")))
print(f"所有输入{s}")
s.sort(reverse=True) # 降序
print(s)
print(f"max={s[0]}") # 也可以max()
print(f"min={s[-1]}") # 也可以用min()
# sum = 0 # sum内置的求和函数
# for i in s:
#     sum += i
avg = sum(s) / len(s)
print(f"avg={avg}")

