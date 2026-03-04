# 字符串
# 定义字符串的三种方式
str1 = "Hello"
str2 = 'world'
str3 = """hello
world"""
print(str1)
print(str2)
print(str3)

print(type(str1))
print(type(str2))
print(type(str3))

# \t 缩进 \n 换行
msg = 'It\'s \nm\te'
print(msg)

msg = """ It's me "what!" """
print(msg)

# 字符串 拼接
s = "hello" "world"
print(s)

s2 = "hello" + "world" # 使用+ 拼接两个字符串，非str类型得先转成str类型
print(s2 + str(1))

# 字符的格式化1： %s 占位符 会将变量类型（"%s...%S" %(变量,...,变量)）
name = "陈都灵"
age = 30
print("大家好，我是%s，我今年%s岁"%(name,age))

# 字符串格式化2：f"内容{变量/表达式}" 企业开发推荐的方式
print(f"大家好，我是{name}，我今年{age}岁")

str1 = "Hello"
for c in str1:
    print(c)