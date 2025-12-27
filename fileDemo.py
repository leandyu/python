
f = open('test.txt', 'w')
f.write("Python 是一个非常好的语言。\n是的，的确非常好！！\n")

with open('test.txt', 'r') as f:
    content=f.read()
    print("内容是：\n", content)

with open('test.txt', 'a') as f:
    f.write("这是一行追加记录\n")
    f.write("这是二行追加记录\n")
    f.write("这是三行追加记录\n")

with open('test.txt', 'r') as f:
    print("f.read(10)   :", f.read(12))       # 读取一定数目的数据，当缺省或者为负，则全部读取
    print("f.readline() :", f.readline())     # 读取一行
    print("f.readlines():", f.readlines())    # 读取多行

with open('test.txt', 'rb') as f:
    print("f.fileno()  :", f.fileno())
    print("f.read(2)   :", f.read(2))
    print("f.tell()    :", f.tell())                     # 当前位置
    print("f.seek(5,0) :", f.seek(3, 0))  # 文件首位置后移x位
    print("f.read(1)   :", f.read(1))
    print("f.seek(1,1) :", f.seek(1, 1))  # 文件当前位置后移x位
    print("f.read(1)   :", f.read(1))

