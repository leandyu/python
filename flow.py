from typing import List

a = 10
if a > 10:
    print(">10")
elif a == 10:
    print("=10")
else:
    print("<10")
"""
range() 函数的工作原理
range(a) 生成一个从 0 开始，到 a-1 结束的整数序列。

range(10) 生成：[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

第一个元素总是 0

最后一个元素是 a-1（这里是 9）
"""
for i in range(a):
    print (i*10)
for i in range(1,a):
        print(i * 10)
for i in range(1,a+1):
        print(i * 10)
for i in range(1,11,2):
        print(i)

fruits = ["apple","banana","cherry"]
for fruit in fruits:
    print(fruit)

person = {"name":"Jack","age":18}
for k, v in person.items():
    print(k, v)

for index, value in enumerate(person):
    print(index, value)

i = 0
while i <= a:
    print(i)
    pass
    print("这里是pass")
    i += 2