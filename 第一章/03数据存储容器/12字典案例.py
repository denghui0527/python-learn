# 购物车的增删查改改
print("欢迎使用购物车~")
menu = """########### 购物车系统 ############
#                    1.添加购物车           #
#                    2.修改购物车           #
#                    3.删除购物车           #
#                    4.查询购物车           #
#                    5.删除购物车           #
#######################
"""


# 商品如何使用字典来存储
# goods = {"apple":{"price":90000,"nums":1000}} 使用字典嵌套


goods = {}

while True:
    print(menu)
    feature = input("请输入要使用的功能")

    match feature:
        case "1":
            print("1")
            goods_name = input("名称：")
            if goods_name in goods:
                print("商品已经存在~")
                continue
            goods_prices = input("价格：")
            goods_nums = input("数量：")

            goods[goods_name] = {"price": goods_prices, "nums": goods_nums}
            print("商品添加完成~")

        case "2":
            print("2")
            goods_name = input("名称：")
            if goods_name not in goods:
                print("商品不存在~")
                continue
            goods_prices = input("价格：")
            goods_nums = input("数量：")

            goods[goods_name] = {"price": goods_prices, "nums": goods_nums}
            print("商品修改完成~")

        case "3":
            print("3")
            goods_name = input("名称：")
            if goods_name not in goods:
                print("商品不存在~")
                continue
            del goods[goods_name]
            print("删除成功~")
        case "4":
            for goods_name, goods_info in goods.items():
                print(f"商品名称：{goods_name}，商品价格:{goods_info['price']}，商品数量{goods_info['nums']}")
        case "5":
            print("Bye~")
            break
        case _:
            print("请按照菜单输入")
