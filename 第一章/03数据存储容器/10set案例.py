# 掌握集合(set)的运算符 &交集 |并集 -差集
# 掌握集合推导式的写法 变量名称 = {i表达式 for i in 集合 if 条件}
# 选修足球学生名单
football_set = {"王林", "曾牛", "徐立国", "遁天", "天运子", "韩立", "厉飞雨", "乌丑", "紫灵"}

# 选修篮球学生名单
basketball_set = {"张铁", "墨居仁", "王林", "姜老道", "曾牛", "王蝉", "韩立", "天运子", "李化元", "厉飞雨", "云露"}

# 选修法语学生名单
french_set = {"许木", "王卓", "十三", "虎咆", "姜老道", "天运子", "红蝶", "厉飞雨", "韩立", "曾牛"}

# 选修艺术学生名单
art_set = {"遁天", "天运子", "韩立", "虎咆", "姜老道", "紫灵"}

#1.找出同时选修了法语和艺术的学生
#方案一：
french_art = french_set.intersection(art_set)
print(french_art)

#方案二：使用&
french_art = french_set & art_set
print(french_art)

#方案三：集合推导式
french_art = {s for s in french_set if s in art_set}
print(french_art)

#2.同时选修了所有四门课程的学生
# 求四个列表的交集
# 方案一：
all_chose = football_set.intersection(basketball_set).intersection(art_set).intersection(french_set)
print(all_chose)

# 方案二：
all_chose = football_set & basketball_set & art_set & french_set
print(all_chose)

#3.找出选修了足球，但是没有选修篮球的学生
# 求足球和篮球的差集
# 方案1：
fb_set = football_set.difference(basketball_set)
print(fb_set)

# 方案二：
fb_set = football_set - basketball_set
print(fb_set)

# 方案3：
fb_set = {s for s in football_set if s not in basketball_set}
print(fb_set)
#4.统计每一个学生选修的课程数量
# 先求出有多少学生
# 利用集合的可重复性来统计每个学生选选修了几门课程
# 方案1
all_students = football_set.union(basketball_set).union(art_set).union(french_set)
print(all_students)

# 方案2
all_students = football_set | basketball_set | art_set | french_set
print(all_students)

# 利用列表的可重复 使用解包创建list
all_list = [*football_set, *basketball_set, *art_set, *french_set]
print(all_list)

for s in all_students:
    print(f"student: {s} 选修了{all_list.count(s)}门课程")
