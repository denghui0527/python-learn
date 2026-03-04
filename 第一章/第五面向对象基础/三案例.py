"""采用面向对象的编程思想,完成教务管理系统的开发。教务管理系统可以管理在校学生的成绩信息,通过
控制台菜单与用户交互,具体的功能如下:
1.添加学生成绩:根据输入的学生姓名、语文成绩、数学成绩、英语成绩,记录在系统中
2.修改学生成绩:根据输入的学生姓名,修改对应的学生成绩
3.删除学生成绩:根据输入的学生姓名,删除对应的学生成绩
4.查询指定学生成绩:根据输入的学生姓名,查找对应的学生成成绩,并输出
5.展示全部学生成绩:展示出系统中所有学生的成绩
"""
"""面向对象抽象：学生Student 教务系统EduManagement 两个对象"""

"""
"
采用面向对象的编程思想,完成教务管理系统的开发。教务管理系统可以管理在校学生的成绩信息,通过控制台菜单与用户交互,具体的功能如下:
    1.添加学生成绩:根据输入的学生姓名、语文成绩、数学成绩、英语成绩,记录在系统中
        1.1输入学生姓名、语文成绩、数学成绩、英语成绩
        1.2检查学生姓名是否已存在,如果学生不存在,再添加(存在则,不添加)
        1.3验证成绩范围(0-100分)
        1.4创建学生对象并添加到系统
    2.修改学生成绩:根据输入的学生姓名,修改对应的学生成绩
        2.1输入要修改的学生姓名
        2.2根据姓名查找该学生,显示该生当前成绩信息
        2.3输入新的语文、数学、英语成绩
        2.4更新学生成绩数据

    3.删除学生成绩:根据输入的学生姓名,删除对应的学生成绩
    4.查询指定学生成绩:根据输入的学生姓名,查找对应的学生成绩,并输出
        4.1输出格式为:"姓名:张三|语文:85|数学:90|英语:88|总分:263"
    5.展示全部学生成绩:展示出系统中所有学生的成绩
 """
class Student:
    def __init__(self,name,chinese,math,english):
        self.name = name
        self.chinese = chinese
        self.math = math
        self.english = english

    def __str__(self):
        return f"姓名:{self.name}|语文:{self.chinese}|数学:{self.math}|英语:{self.english}|总分:{self.chinese+self.math+self.english}"

    def update_score(self,chinese=None,math=None,english=None):
        if chinese is not None:
            self.chinese = chinese
        if math is not None:
            self.math = math
        if english is not None:
            self.english = english

# 教务管理系统
class EduManagement:
    system_version = "1.0"
    system_name = "教务管理系统"

    def __init__(self):
        self.student_list = [] #列表，存储学生对象：记录在校学生的成绩，这里用的空列表，并且init方法没有提供初始值，后面根据添加学生成绩的操作往最高列表里添加值

    # 添加学生成绩
    def add_student(self):
        # 输入学生姓名、语文、数学、英语成绩
        stu_name = input("学生姓名：")
        # 遍历学生对象列表，判断学生是否已存在
        for stu in self.student_list:
            if stu.name == stu_name:
                print(f"{stu_name}的成绩已经存在系统中")
            return
        chinese_score = int(input("语文成绩："))
        math_score = int(input("数学成绩："))
        english_score = int(input("英语成绩："))
        # 检验分数
        if 0 <= chinese_score <= 100 and 0 <= math_score <= 100 and 0 <= english_score <= 100:
            # 创建学生对象添加到列表里
            stu = Student(stu_name,chinese=chinese_score,math=math_score,english=english_score)
            self.student_list.append(stu)
            print(f"{stu_name}成绩添加成功")
        else:
            print("各科成绩必须在0~100分的范围内！")

    # 修改学生成绩
    def modify_student(self):
        # 输入修改学生的姓名
        stu_name = input("修改的学生姓名：")
        # 遍历学生对象列表，判断学生是否已存在
        for stu in self.student_list:
            # 找到了要修改成绩的同学
            if stu.name == stu_name:
                # 输出当前学生的创建
                print(f"{stu_name}的成绩：{stu}",)
                chinese_score = int(input("语文成绩："))
                math_score = int(input("数学成绩："))
                english_score = int(input("英语成绩："))
                # 检验分数
                if 0 <= chinese_score <= 100 and 0 <= math_score <= 100 and 0 <= english_score <= 100:
                    # 调用当前stu对象的实例方法修改分数
                    stu.update_score(chinese_score,math_score,english_score)
                    print(f"{stu_name}成绩修改成功")
                    print(f"{stu_name}当前的成绩：{stu}")
                    return
                else:
                    print("各科成绩必须在0~100分的范围内！")
        # 循环里没找到学生
        print(f"{stu_name}不存在，修改失败")
        return

    # 删除学生成绩
    def delete_student(self):
        # 输入删除学生的姓名
        stu_name = input("删除的学生姓名：")
        for stu in self.student_list:
            if stu.name == stu_name:
                print(f"{stu_name}的成绩：{stu}")
                self.student_list.remove(stu)
                print(f"{stu_name}删除成功")
                return
        print(f"{stu_name}学生不存在")
        print("删除失败！！！")

    # 查询指定学生成绩
    def query_student(self):
        # 输入查询学生的姓名
        stu_name = input("删除的学生姓名：")
        for stu in self.student_list:
            if stu.name == stu_name:
                print(f"{stu_name}当前的成绩：{stu}")
                return
        print("没有这个学生")


    # 展示全部学生成绩
    def show_student(self):
        if self.student_list:
            for stu in self.student_list:
                print(stu)
        else:
            print("当前系统没有学生")

    def run(self):
        while True:
            print(f"系统名：{self.system_name}")
            print(f"教务系统版本：{self.system_version}")
            menu = """菜单：
            1.添加学生
            2.删除学生成绩
            3.修改学生成绩
            4.查询学生成绩
            5.展示学生成绩
            6.退出系统"""
            print(menu)
            do = input("请输入：")

            """异常捕获"""
            try:
                match do:
                    case "1":
                        self.add_student()
                    case "2":
                        self.delete_student()
                    case "3":
                        self.modify_student()
                    case "4":
                        self.query_student()
                    case "5":
                        self.show_student()
                    case "6":
                        break
            except ValueError as e:
                print("输入的数据又问题，请检查，然后重新输入",e)
                continue
            except Exception as e:
                print("程序运行出错了，请重新选择 ~")


if __name__ == '__main__':
    """测试代码"""
    stu1 = Student("dh",chinese=90,math=85,english=90)
    print(stu1)
    stu1.update_score(math=100)
    print(stu1)

    list1 = []
    print(not list1)
    tuple1 = ()
    print(not tuple1)
    set1 = set()
    print(not set1)
    dict1 = {}
    print(not dict1)
    str1 = ""
    print(not str1)

    edu_management = EduManagement()
    edu_management.show_student()
    edu_management.run()