# 变量 = 字面量
# 字面量：数字（整型/浮点型），boolean（True1/False0），str，None，容器类型（列表，元组，字典）
# 变量：存储单个数据的容器 动态数据类型，类型的检查在运行时进行，同一个变量可以被赋值为不同类型的值
# 标识符：变量，函数，类名，字母数字下划线，数字不能开头，蛇形命名法，大小写敏感

num1, num2 = 10, 12
print(num1, num2)

a, b, c = 100, 200, 300
print(a, b, c)
tmpa,tmpc = a,c
c = a
a = b
b = tmpc
print(a,b,c)

type(a)
print(type(b))