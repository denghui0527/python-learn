# # 字符串是字符的容器，一个字符串可以存任意数量的字符 python当中只有str类型 “python” ‘python’ “”“python”“”
# # 特点：不可变性(无法修改)，有序性，可迭代性
# # 和列表一样有下标索引，和切片
#
# s = "Hello World"
# print(s.index("World"))
# print(s[6])
#
# # s[6] = "X"  TypeError: 'str' object does not support item assignment
#
# for i in s:
#     print(i, end=" ")
# print(s[:6])
# print(s[6:])
#
# # 切片操作，步长得和截取的方向一致 <--
# print(s[-1:-6:-1]) #字符串被反转
# print(s[::-1])
#
# # 字符串的常用方法： 不会修改原来的字符串
# s.split("-")
# s.find("World")
# s.count("o")
# s.strip("*")
# s.strip("*")
# s.upper()
# s.lower()
# print(s.replace(" ", "-"))
# print(s.startswith("He"))
#
# # 验证邮箱个格式，一个@ 至少一个.
# s = input("输入邮箱：")
# if s.count("@") == 1 and "." in s:
#     print(f"合法{s}")

s1 = '123'
s2 = '321'
print(s1 == s2)
s3 = []
for c in s2:
    s3.append(c)
print(s3)
s1 = ['1','2','3']
s2 = ['1','2','3']
print(s1 == s2)
