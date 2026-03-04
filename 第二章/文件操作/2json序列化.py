import json
"""
json.dump()：将Python对象编码成JSON字符串并写入文件
"""
obj = {
    "name": "小王",
    "age": 18,
    "hobby": ["football", "basketball"]
}

# 序列化，python对象序列化成json
with open("obj.json", "w", encoding="utf-8") as f:
    # ensure_ascii=False，非ascii中文不进行转码
    # indent=2，缩进
    json.dump(obj, f, ensure_ascii=False,indent=2) # 默认是ascii编码，中文会乱码，所以需要设置ensure_ascii=False,跳过一个参数，得使用关键字传参

"""
json.load()：将JSON字符串解码成Python对象
"""
# 反序列化
with open("obj.json", "r", encoding="utf-8") as f:
    obj = json.load(f)
    print(type(obj))  # <class 'dict'> dict对象
    print(obj)