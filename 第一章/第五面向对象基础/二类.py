# 定义类
# class 类名: # 类的命使用大驼峰：UserInfo
#     pass

"""创建对象
对象名 = 类名()
给对象添加属性 ---> 不推荐在创建看对象之后动态的给对象添加属性
对象名.属性名 = 属性值
__dict__python中用户自定义实例的一个特殊属性，用于以字典形式存储对象的属性
"""
class Car:
    pass
c1 = Car()
c1.brand = "BMW"
c1.name = "X5"
c1.price = 150000
print(c1)
print(c1.__dict__)
c2 = Car()
print(c2.__dict__)

""" 推荐的类的定义：在类定义时就指定对象的属性
class 类名：
    def __init__(self, 参数列表): # __init__初始化方法，对象创建后自动调用，主要用于设置对象的初始化状态(设置对象属性)
        self.属性名 = 参数值 # 参数列表里的self表示当前创建的实例对象

创建对象
对象名 = 类名(参数列表)

函数与方法：函数定义在类的外部，方法也是函数，只不过定义在类的内部
"""
class Car:
    def __init__(self, brand, name, price):
        self.brand = brand
        self.name = name
        self.price = price
        print("Car类型的对象初始化完毕，对象属性已经添加完毕")

c3 = Car("MZD","X5",150000)
print(c3.brand, c3.name, c3.price)
print(c3.__dict__)
print(c3)


"""实例方法：实例方法的定义语法和函数定义方式一致

class 类名：
    def __init__(self, 参数列表): 
        self.属性名 = 参数值 
       
    def 方法名(self,形参列表)： # 实例方法的第一个参数必须是self
        pass 

方法调用
对象名 = 类名(参数列表)
对象名.方法名(实参) # 调用不用传self
"""

class Car:
    def __init__(self, brand, name, price):
        self.brand = brand
        self.name = name
        self.price = price
        print("Car类型的对象初始化完毕，对象属性已经添加完毕")

    def running(self):
        print("正在行驶")

c3 = Car("MZD","X5",150000)
print(c3.brand, c3.name, c3.price)
print(c3.__dict__)
print(c3)
c3.running()

print("===============================")
# 魔法方法未定义演示
c4 = Car("MZD","X5",150000)
print(c4) #<__main__.Car object at 0x000001B6C9989370>，未定义__str__时，print对象名输出的是地址
print(c3 == c4) # False 未定义__eq__方法时，比较的是两个对象的地址
#print(c3 > c4) # TypeError: '>' not supported between instances of 'Car' and 'Car' 未定义__lt__时，无法比较两个类的大小



"""魔法方法：python中以双下划线开头和结尾的特殊方法，用于定义类的特殊行为，比如：__init__
魔法方法不需要手动调用，python会在合适的时机自动调用
常见的魔法方法：
    __init__: 初始化方法
    __str__：字符串表示的方法
    __eq__：比较两个对象是否相等（equal）
    __lt__, __le__, __gt__, __ge__：比较像个对象的大小
"""

class Car:
    # 类属性，所有实例共享(也可以通过对象访问，推荐使用类名访问)
    wheel = 4
    def __init__(self, brand, name, price):
        self.brand = brand
        self.name = name
        self.price = price
        print("Car类型的对象初始化完毕，对象属性已经添加完毕")

    def running(self):
        print("正在行驶")

    def __str__(self):
        return f"{self.brand} {self.name} {self.price}" # 指定print对象名时输出，不在是默认输出地址

    def __eq__(self, other):
        return self.brand == other.brand and self.name == other.name and self.price == other.price # 根据对象的属性判断两个对象是否相等

    def __lt__(self, other): # <
        return self.price < other.price # 指定对象大小的比较规则

c3 = Car("MZD","X5",150000)
print(c3) # 自动调用__str__

c4 = Car("MZD","X6",1500000)
print(c4)

print(c3 == c4) # 自动调用__eq__
print(c3<c4) # 自动调用__lt__


"""实例属性与类属性
    实例属性：每个具体对象的属性，每个对象都是独立的。（各个对象特有的数据） --> __init__方法里的属性，通过 对象名.属性 来访问
    类属性：属于类本身的属性，所有实例共享的。（所有对象共享的数据或配置） --> 定义在__init__方法外，通过 类名.属性 来访问
    
说明：由于类属性是所有对象共享的数据或配置，对象名.属性 也能访问到类属性，如果通过对象访问类属性：访问顺序是 先找同名的实例属性，找不到再查走类属性。
"""