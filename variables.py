# 单选注释
"""
多行注释
"""

print ("hello world")

print (type(123.456))

float_type = type(123.456)
print (float_type)

name = "测试"
print (name)


# 数据类型转换
num_str = str(11)
print (type(num_str), num_str)

str_num = int("12")
print (type(str_num), str_num)

str_float = float("13.456")
print (type(str_float), str_float)

# a的16进制是61,即97
str_bytes = bytes('a', 'utf-8')
print (type(str_bytes), str_bytes, str_bytes.hex(),
       str_bytes.isdigit(), str_bytes.isalnum(),
       str_bytes.isalpha(), str_bytes.islower())

# 算术符
print (10/9)
print (10//4)  # 取整除
print (10%7)   # 取余
print (2**3)   # 指数

num = 3
num **= 2
print (num)  # 3*3
num //= 2
print (num)  # 9//2 = 4
num %= 3
print (num)  # 4%3

# string定义
# 1 单引号
str0 = 'a'
str1 = '测试1'
str2 = "测试2"
str3 = """\"测试3\""""
print(str0, str1, str2, str3)
print(str0 + ',' + str1 + ',' + str2 + ',' + str3 + ',', 100)
print(str0 + ',' + str1 + ',' + str2 + ',' + str3 + ', ' + str(100))

print("a %d %1.3f %s" % (1, 19.99, "测试"))
print("a %d %7.3f %s" % (1, 19.99, "测试"))
print("a %d %4.3f %s" % (1, 19.99, "测试"))
"""
结果：
a 1 19.990 测试
a 1  19.990 测试
a 1 19.990 测试
"""
a = 100
print(f'测试用例, {a}, 测试1：{str1}, 测试3：{str3}, 4//3的结果：{4//3}')


# 数据输入
print("please input your name")
name = input("your name?\n")
print(f"your name is {name}")
age = input("your age?\n")
print(f"your age is {int(age)}")
