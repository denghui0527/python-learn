# 统计学生成绩
# 掌握：二维元组的操作
students = (
    ("S001","王林",95,92,98),
    ("S001","张三",85,92,78),
    ("S001","李四",85,92,78)
)

print(f"学号\t\t姓名\t\t语文\t\t数学\t\t英语\t\t总分\t\t平均分")
# 计算每个学生的总分和平均分
# # 方案1：使用下标访问
# for s in students: #("S001","王林",95,92,98),
#     total = s[2]+s[3]+s[4]
#     avg = total/3
#     print(f"{s[0]}\t\t{s[1]}\t\t{s[2]}\t\t{s[3]}\t\t{s[4]}\t\t{total}\t\t{avg:.1f}")

# 方案二：使用元组解包
for s_id,name,chinese,math,english in students: #("S001","王林",95,92,98),
    total = chinese+math+english
    avg = total/3
    print(f"{s_id}\t\t{name}\t\t{chinese}\t\t{math}\t\t{english}\t\t{total}\t\t{avg:.1f}")

# 计算各科的成绩的最低分、最高分、平均分
# 使用列表推导式来拉平数据
chinese_scores = [s[2]for s in students]
# print(chinese_scores)
math_scores = [s[3] for s in students]
english_scores = [s[4] for s in students]

avg_chinese_scores = sum(chinese_scores)/len(students)
avg_math_scores = sum(math_scores)/len(students)
avg_english_scores = sum(english_scores)/len(students)

print(f"语平均分{avg_chinese_scores:.1f} 最高分{max(chinese_scores)}")
print(f"数学均分{avg_math_scores:.1f} 最高分{max(math_scores)}")
print(f"语平均分{avg_english_scores:.1f} 最高分{max(english_scores)}")

# 查找平均分大于90的学生 这里也可以使用元组解包的形式来提高代码的可读性
for s in students:
    avg = (s[2]+s[3]+s[4])/3
    if avg >=90:
        print(f"s{s[0]} {s[1]} {s[2]} {s[3]} {s[4]}")
