# 运输符：算术运算符，赋值运算符，逻辑运算符，比较运算符

# 算术运算符：+ - * /(结果是的浮点数) //整除 %取余 **幂
# 二进无法表示所有十进制小数，所以在进行十进制的浮点数计算时会有精度丢失
num1 = 0.02
num2 = 0.01
num3 = 85%3
print(type(num1))
print(num1 - num2)
print(num3)

# 逻辑运算符 and or not is
num = int(input("请输入一个整数："))
if 10 <= num <= 20:
    print(True)
