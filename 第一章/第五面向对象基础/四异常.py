""" 在实际开发过程中，不要因为一个异常导致整个程序挂掉，使用异常捕获，捕获到异常之后做预案处理"""
# try:
#     可能出现按异常的业务代码
# except [异常类型 as 变量名]: # []里的内容可以不写，不写就是要捕获所有的异常
#     出现异常时的预案
# [finally:
#     不管是否出现异常，都会执行的代码 ]

try:
    print("=====================")
    # print(my_name)
    # print(1/0)
    print("ABC"[10])
    print("=====================")
except NameError as e:
    print("名字不存在，错误信息：",e)
    print(type(e))
except ZeroDivisionError as e:
    print("0不能做被除数，异常信息：",e)
except IndexError as e:
    print("索引错误：",e)
except Exception as e: # 所有异常的父类
    print("程序运行出错，请联系管理员：",e)
finally: # 无论程序是否正常运行，finally代码块里的代码都会正常运行
    print("释放资源 ~")

"""异常传递：异常在函数调用中层层上报的过程，直到有人处理它，或者程序崩溃。
"""
def fun1():
    print("fun1... running ...")
    fun2()

def fun2():
    print("fun2... running ...")
    fun3()

def fun3():
    print("fun3... running ...")
    print(my_color)

if __name__ == '__main__':
    # fun1()
    """推荐在主程序中捕获异常来处理，fun2，fun3可能处理后还得上报"""
    try:
        fun1()
    except Exception as e:
        print("程序运行出错了，请联系管理员，错误信息：",e)