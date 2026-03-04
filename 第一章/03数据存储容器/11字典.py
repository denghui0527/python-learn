#dict 键值对key:value类型的数据，通过key来找到value，key不能重复(如果重复，后面的key:value会覆盖前面的)
# 字典和集合一样都用{}来定义
dict1 = {"王林":676,"韩立":700,"王林":699}
print(type(dict1))
print(dict1)
#定义空字典
dict2 = {}
dict3 = dict()
#根据key获取value 使用[]
score = dict1["王林"]
print(score)
dict1["韩立"] = 720 # 使用[]修改
print(dict1)
# 注意！！！ 字典的value可以是任何类型的数据，而key不能为可变类型(如：不能为列表list、集合set、字典dict)。key必须是不可变类型(str,int,float,tuple)
# 字典和集合都没有索引下标，不能根据索引获取值，只可以根据key获取value

# 字典操作
# 添加/修改/查询 都使用[key]
# 删除  value = dict.pop(key) pop能够删除并获取value; del dict[key]
# 其他查询 dict.get(key)
# dict.keys()获取所有的key
# dict.values()获取所有的values
# dict.items() 获取所有的key-value键值对

print(dict1.keys()) #dict_keys(['王林', '韩立'])
print(type(dict1.keys()))
print(dict1.values()) # dict_values([699, 720])
print(dict1.items())# dict_items([('王林', 699), ('韩立', 720)])

# 删除
dict4 = {"dh":180,"zzy":170,"xty":30}
# value = dict4.pop("xty")
# print(value)
# print(dict4)
del dict4["xty"]
print(dict4)

# 遍历
for k in dict4.keys():
    print(k, dict4[k])
print("============")

for item in dict4.items():
    print(item[0], item[1])
print("============")
for k,v in dict4.items():
    print(k,v)
print("============")
