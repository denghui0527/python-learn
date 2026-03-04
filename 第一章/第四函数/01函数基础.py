# 函数可以返回多个值（会被封装成元组）
def add_div(a,b):
    return round(a+b,1),round(a/b,1) # round 设置小数位
ret = add_div(1,2)
print(ret)
print(type(ret))
# 解包
add,div= add_div(1,2)
print(add,div)

# 函数说明文档 Docstring写在函数开头，用三引号包裹的字符串，用于解释函数的功能、参数、返回值等信息，方便调用者清楚函数的具体作用及细节
def add_sub(a,b):
    """
    计算两个数的和差
    :param a: 一个数
    :param b: 一个数
    :return: 和 差
    """
    return round(a+b,1),round(a-b,1)
help(add_sub)
ret = add_sub(1,2)
print(ret)

# 1.计算三角形面积
def triangle_area(base,height):
    """
    计算三角形的面积
    :param base: 底
    :param height: 高
    :return: 面积
    """
    return (base*height)/2

#2.计算传入字符串中元音字符的个数
def vowel_nums(s):
    """
    计算字符串中元音字符的个数
    :param s: 传入的字符串
    :return: 元音字母的个数
    """
    count = 0
    for char in s:
        if char in "aeiouAEIOU":
            count += 1
    return count

#3.计算成绩列表的最高分、最低分、平均分
def calculate_score(scores):
    """
    计算列表的平均值，最大值，最小值
    :param scores:
    :return:
    """
    return round(sum(scores)/len(scores),1),max(scores),min(scores)


