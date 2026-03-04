 # match case适用于穷举值类型的判断
# if 适用于复杂范围类型的判断
day = input("今天星期几？")
match day:
    case "1":
        print("1")
    case "2":
        print("2")
    case "3":
        print("3")
    case "4":
        print("4")
    case "5":
        print("5")
    case "6" | "7" if day != "汉字" :
        print("6/7")
    case _: # 匹配其他的情况
        print("None")
