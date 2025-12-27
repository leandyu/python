from logging import exception

try:
    # 1/0
    # print(name)
    pass
except (NameError, ZeroDivisionError) as e:
    print(e)
else:
    print("pass")
finally:
    print("finally")