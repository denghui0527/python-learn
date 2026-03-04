# 文件操作：打开、读/写、关闭
f = open("静夜思.txt", "w",encoding="utf-8") # w 模式，文件不存在会创建文件； 跳着传参得用关键字传参
try:
    f.write("窗前明月光，\n")
    f.write("疑是地上霜，\n")
    f.write("举头望明月，\n")
    f.write("低头思故乡。")
finally: # 不管是否出现异常，都会执行的代码
    print("文件已关闭")
    f.close() # 关闭文件，必须关闭文件，否则这个文件会一直被python占用，其他程序无法操作(修改)这个文件

f = open("静夜思.txt","r",encoding="utf-8") # r 模式，文件不存在会报错
# f = open("望庐山瀑布.txt","r",encoding="utf-8") # r 模式，文件不存在会报错
# print(f.read())

content_list = f.readlines()
for content in content_list:
    print(content.strip()) # print自带一个换行

"""推荐使用with代替try-finally
with语句（上下文管理器）的核心作用就是确保资源总是被正确获取和释放（即使发生异常，也会内正确释放），也是项目开发中的推荐方式。
"""
with open("静夜思2.txt","w",encoding="utf-8") as f: # f就是open的返回值
    f.write("窗前明月光，\n")
    f.write("疑是地上霜，\n")
    f.write("举头望明月，\n")
    f.write("低头思故乡。")
