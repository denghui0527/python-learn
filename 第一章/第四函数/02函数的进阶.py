#1.函数变量的作用域
#2.函数参数详解
#3.匿名函数

#1.变量作用域
# 全局变量：函数体外，通常定义在文件的顶部
# 局部变量：函数体内，只能在函数体内使用
num = 100 # 全局变量
def add(a,b):
    pi = 3.14 # 局部变量
    # print(num) # 访问全局变量
    # # 这里实际上还是在函数体内定义局部变量
    # num = 10000
    # print(num)
    global num # 得先声明为全局变量，才能在函数体内修改全局变量，尽量避免在实际的开发中在函数体内修改全局变量，除非特殊场景
    num = 10000
    print(num)
    return a + b
add(1,2)
print(num)


# 2.函数传参
#a.位置参数，使用场景：参数少，不超过3个
#b.关键字传参：键=值，不要求顺序，使用场景：参数多或易混淆的场景
def reg_stu(name,age,gender,city):
    print(name,age,gender,city)
reg_stu(age=10,gender="男",city="武汉",name="denghui") # 只使用关键字传参
reg_stu("zzy",city="wuhan",age=9,gender="女") # 位置传参和关键字传参混用，关键字参数必须在位置参数之后

# c函数的默认参数
# 默认参数也称为缺省参数，用于定义函数时，为参数提供默认值，调用函数时，可以不传递有默认值的参数
def reg_stu(name,age,gender,city="北京"):# 默认参数必须放在没有默认值的参数列表的后面，一个函数在定义时是可以设置多个默认参数的
    print(name,age,gender,city)

reg_stu(name="zhangsan",age=11,gender="nan")
reg_stu(name="lisi",age=11,gender="nan",city="上海")

print("===============================")
# d不定长参数
# 不定长参数也叫可变参数，用于函数定义及调用时参数个数不确定(0个或多个)的场景
# 类型：
#  处理不定长的数据   位置传递：*args,原理：传递的所有匹配的位置参数都会被args变量收集并封装为一个元组，args是元组类型(并不会封装关键字参数)
#  处理不定长的选项   关键字传递: **kwargs,原理：被kwargs封装成一个字典类型
def calc_data(*args,**kwargs): # 如果两种不定长参数都存在，则需要先定义不定长位置，在定义不定长关键字
    avg_num = sum(args)/len(args)
    max_num = max(args)
    min_num = min(args)
    if kwargs.get("round") is not None: # 使用kwargs["key"],如果字典里没有key会报错，get方法不会
        avg_num = round(avg_num,kwargs["round"])
    if kwargs.get("print"):
        print(f"平均值：{avg_num}，最小值：{min_num}，最大值：{max_num}")
    return avg_num,min_num,max_num

print(calc_data(2,3,4))
print(calc_data(1, 2, 3, 4,round=1,print=True))

print("========================")
# e 参数类型
# 普通参数：数字、布尔、字符串、列表、元组、字典
# 特殊参数：函数
def add(a,b):
    return a + b
def sub(a,b):
    return a - b
def calc(a,b,oper): # oper不带引号，不是字符串，而是函数名
    return oper(a,b) # 函数调用
ret = calc(1,2,add)
print(ret)

print("==============================================")
# f匿名函数
# 变量名 = lambda 参数列表 : 函数体
# 通过变量名调用，匿名函数不能换行，函数逻辑简单(单行表达式)且只在一个地方使用时可以考虑使用匿名函数(通常作为高阶函数的参数使用)
# 需要写return，会自动返回
out_line = lambda : print("========")
add = lambda x,y: x + y
out_line()
print(add(10, 2))

# 需求：完成如下列表的排序操作，按照每一个元素的字符个数，从小到大排序
data_list = ["C++","C","Python","Java","PHP","JavaScript","Rust"]
print(data_list)
data_list.sort() # 默认按照字典序排序
print(data_list)

data_list.sort(key= lambda item:len(item)) # key是一个函数，用于指定排序的逻辑
print(data_list)