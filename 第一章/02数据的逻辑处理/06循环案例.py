# # 正确的用户名和密码 admin/666888 zhangsan/123456
# flag = False
# while flag == False:
#     user_name = input("username:")
#     password = input("password:")
#
#     match user_name:
#         case "admin":
#             if password == "666888":
#                 print("admin用户登录成功")
#                 flag = True
#             else:
#                 print("登录失败")
#         case "zhangsan":
#             if password == "123456":
#                 print("zhangsan用户登录成功")
#                 flag = True
#             else:
#                 print("登录失败")
#         case "":
#             print("用户名为空")
#         case _:
#             print("用户不存在")

# break跳出循环
# continue会跳过本次循环后面的内容
while True:
    user_name = input("username:")
    password = input("password:")
    if user_name == "" or password == "":
        print("用户名和密码为空，请重新输入")
        continue
    if user_name == "admin" and password == "666888":
        print("登录成功！！！")
        break
else:
    print("有break不会执行这里的")

