import random

random_number = random.randint(1,100)#[1,100]包括两个端点 生成随机数
while True:
    number = int(input("数字已经生成，来猜猜这个数字吧！！！\n输入你猜的数字："))
    if number == random_number:
        print(f"猜对啦！！！就是{random_number}")
        break
    if number > random_number:
        print("猜大了")
    if number < random_number:
        print("猜小了")
