# type() 获取字面量或者变量的数据类型
from types import NoneType

print(type("nihao"))
print(type(True))
print(type(3.14))
print(type(None))

# boolean isinstance(数据，类型)检查数据是否是指定类型
num = 1
print(isinstance(num, int))
print(isinstance(num, NoneType))
num = None
print(isinstance(num, NoneType))