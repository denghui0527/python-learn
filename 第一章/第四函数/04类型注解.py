# python会更具字面量自动推断变量的类型，python是动态类型语言，类型注解只起提示作用，类型注解的提示改变不了python是动态类型的事实
# 类型注解/类型提示
# 语法：变量: 类型
a: int = 10
# 容器类型： 变量: 容器类型[基本类型]
names: list[str| int] = ["qqq","111",111]
phone: set[str] = {"111","222"}
options: dict[str,int] = {"count":0}
goods: tuple[str,int,int] = ("手机",5999,1)


# 函数类型注解(对于需要团队协作开发和长期维护的项目，推荐使用类型注解)
# 返回值：在:前用->指定
def calc_data(scores: list[int]) -> tuple[int, int, float]:
    max_score = max(scores)
    min_score = min(scores)
    avg_score = sum(scores) / len(scores)
    return max_score, min_score, avg_score


def e_commerce_Order_Calculator(*args: tuple[(str, int, int)], coupon = 0, scores = 0, shipping_cost = 0.0)  -> float:
    """

    :param args:
    :param coupon:
    :param scores:
    :param shipping_cost:
    :return:
    """
    print(args)
    # 1.计算商品价格
    goods_fare = 0
    for good in args:
        goods_fare += good[1]*good[2]

    # 2.计算优惠卷和积分抵扣
    if goods_fare > 5000 and coupon <= goods_fare:
        goods_fare = goods_fare - coupon - scores // 100
    # 3.计算运费
    goods_fare += shipping_cost
    # 4.得到总金额
    return goods_fare

goods_info = (("手机",10000,2),("耳机",2000,2))
print(e_commerce_Order_Calculator(*goods_info))