# # 输入 input 输出 print，input接收的类型都是str类型
# msg = input("请输入你的名字:")
# print(type(msg))
# print(f"欢迎{msg}")

total_money = 10000
password = input("请输入密码：")
money = input(f"当前账户余额{total_money}，请输入取款金额：")
if password == "1234":
    new_total_money = total_money - int(money)
    if new_total_money >= 0:
        total_money = new_total_money
        print(f"取款成功，还剩下{total_money}")
    else:
        print("余额不足，取款失败")