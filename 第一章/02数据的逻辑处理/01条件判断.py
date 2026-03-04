#if condition:
#  在python当中 通过缩进来表示代码的层级关系 四个空格或者一个tab键

score = 701
if score >= 700:
    print("我要上清华")

# # b站账号密码登入
# user_name = input("账户名：")
# password = input("密码：")
#
# if user_name == 18888888888 and password == 666888:
#     print("登入成功")
# else:
#     print("failed")
#
# 判断闰年
year = int(input("请入年份："))
if year % 10 != 0:
    if year % 4 ==0:
        print(f"{year}是闰年")
elif year % 400 ==0:
        print(f"{year}是闰年")
else:
    print(f"{year}不是闰年")