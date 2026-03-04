# N的阶乘 --->递归：函数自己调用自己
# 公式：f(n) = n * f(n-1)
def factorial(n):
    if n == 1: # 递归结束终结点
        return 1
    return n * factorial(n - 1)

print(factorial(10))


print("=====================")
"""
电商订单计算器
定义一个函数，用于根据传入的一批商品信息（商品名、价格、数量）、优惠（优惠券、积分抵扣）、运费信息计算订单的总金额。
具体规则如下：
优惠券需要商品金额满5000才可以使用，且优惠券金额不能超过商品总价。
积分抵扣需要商品总金额满5000才可以使用，100积分抵扣1元（且抵扣金额不能超过商品总价，积分只能整百抵扣）。
"""
# 商品有一批，属于不确定数据类型，使用不定长位置参数
# 价格的计算公式：金额满5000，优惠卷不超过商品价格，付费 = 商品价格*数量 - 优惠卷的价格 - 积分抵扣 + 运费
# (("手机"，"2000",1),())
def e_commerce_Order_Calculator(coupon,scores,shipping_cost,*args): # 不定长参数必须放在最后面，**kwargs又要放到8args得后面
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
# *args的原理是把参数收集起来封装到一个元组里
# 我把goods_info 封装成了一个元组，在我看来是一个二维元组，python解释器会把参数搜集成 一个元组((("手机",10000,2),("耳机",2000,2)),)
# 使用解包传参
# 传参方式1
print(e_commerce_Order_Calculator( 500, 10000, 10,*goods_info))
# 传参方式2
print(e_commerce_Order_Calculator( 500, 10000, 10,("手机",10000,2),("耳机",2000,2)))



def e_commerce_Order_Calculator(*args,coupon = 0,scores = 0,shipping_cost = 0.0): # 不定长位置参数放在最前面，后面的参数传参要使用关键字参数传参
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


print(e_commerce_Order_Calculator(*goods_info, coupon=0, scores=0, shipping_cost=0.0))