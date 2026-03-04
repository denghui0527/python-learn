# 1.导入模块
# 2.自定义模块
# 3.软件包

# 导入模块：使用模块前必须先导入
# 导入模块
import random,os # random.randint()
import random as rnd # rnd.randint()
# 导入模块里的功能 功能可以是函数、变量、类、方法
from random import randint # randint()
from random import randint as rint # rint()
from random import * # randint()

# __开头和结尾的变量都是python的内置变量
__all__ = ["test"] # 控制import * 具体导入哪些功能，[str]
def test():
    pass

if __name__ == '__main__': # __name__判断当前模块是被导入(__name__ 值为模块名# )的还是被当做main模块执行的
    test()
