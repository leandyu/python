# 多返回值
def multi_params_return():
    return 1, "hello", True
int_1, str_1, logic_1 = multi_params_return()
print(int_1, str_1, logic_1)

# 关键字参数 + 默认参数， 默认参数必须写在最后！！！
def key_parma_pass(a, b, c=0):
    return a, b, c
x, y, z = key_parma_pass(b=2, a=1)
print(x, y, z)

# 不定长参数, 位置不定长 *号
# *args默认是元组(tuple)类型
def var_position_parma_pass(*args):
    print(f"args的类型：{type(args)}, 内容:{args}")
var_position_parma_pass("jack", 18, True)

# 不定长参数, 关键字不定长 **号
# **kwargs默认是字典(dict)类型
def var_key_parma_pass(**kwargs):
    print(f"kwargs的类型：{type(kwargs)}, 内容:{kwargs}")
var_key_parma_pass(name="jack", age=18, audit=True)

# 函数作为参数传递
# 固定参数
def call_func(pass_func):
    result = pass_func(1,2)  # 固定参数了
    print(result)
def add(x, y):
    return x + y
def sub(x, y):
    return x - y
call_func(add)
call_func(sub)

# 指定传递固定参数
def call_func(pass_func, x, y):
    result = pass_func(x,y)
    print(result)
def add(x, y):
    return x + y
def sub(x, y):
    return x - y
call_func(add,1,2)
call_func(sub,4,2)

# 使用partial预先绑定参数
from functools import partial
def call_func(pass_func):
    result = pass_func()  # 调用已经绑定参数的函数
    print(result)
def add(x, y):
    return x + y
def sub(x, y):
    return x - y
call_func(partial(add, 11, 2))  # 使用 partial 预先绑定参数
call_func(partial(sub, 14, 2))

# 使用*args接收不定参数
def call_func(pass_func, *args):
    result = pass_func(*args)  # 解包参数
    print(result)
def add(x, y):
    return x + y
def sub(x, y):
    return x - y
call_func(add, 21, 2)  # 传递函数和参数
call_func(sub, 24, 2)

# 使用lambda包装函数调用
def call_func(pass_func):
    result = pass_func()
    print(result)
def add(x, y):
    return x + y
def sub(x, y):
    return x - y
call_func(lambda: add(31, 2))  # 使用 lambda 包装函数调用
call_func(lambda: sub(34, 2))

# lambda 匿名函数
# 格式: lambda 传入参数：函数体(一行代码）
def call_func(pass_func):
    result = pass_func(1,2)  # 固定参数了
    print(result)
call_func(lambda x,y:x+y)

# lambda 嵌套
f = lambda z : lambda x,y : sub(x, y)
print(f(1)(44, 1))   # 先调用f(1），然后调用返回的函数（44，1）

# 接受元组解包
f = lambda z, args : sub(*args)
print(f(1,(44,1)))

# 使用柯里化
f = lambda z: lambda *args : sub(*args)
print(f(1)(44,1))

# 柯里化函数
# 柯里化（Currying） 是一种函数转换技术，它把接受多个参数的函数转换成一系列接受单个参数的函数
def add_curried(x):
    def inner1(y):
        def inner2(z):
            return x + y + z
        return inner2
    return inner1
print(add_curried(1)(2)(3))  # 输出: 6

# *在参数中间的作用
"""
# 这才是常见的Python代码
def process_data(data, *, verbose=False, timeout=30):
    # 处理数据
    if verbose:
        print("Processing...")
    return result

# 使用默认参数或partial
process_quickly = partial(process_data, timeout=10)

* 的作用
* 用来分隔位置参数和关键字参数，它表示：
* 前面的参数只能作为位置参数传递
* 后面的参数必须作为关键字参数传递
"""

# 函数传参
"""
Python的参数传递是传对象引用：
1.不可变对象：函数内修改会创建新对象，不影响外部（像传值）
    数字：int, float, complex
    字符串：str
    元组：tuple
    布尔：bool
    frozenset
2.可变对象：函数内修改会影响原对象（像传引用）
    列表：list
    字典：dict
    集合：set
    自定义对象
3.重新赋值：不会影响外部变量，只是让参数引用新对象
"""

# 不可以对象
def test_immutable(s):
    s = s + " world"  # 创建新字符串对象
    print("函数内:", s)
text = "hello"
print("原函数:", text)
test_immutable(text)
print("函数外:", text)  # 还是 "hello"

list1 = [1, 2, 3]  # 创建列表对象
print(list1)
list2 = list1       # list2引用同一个列表对象
list2.append(4)     # 修改同一个对象，list1也看到变化
print(list1,list2)

# 不变对象
def test_mutable(d):
    d["new_key"] = "new_value"  # 修改原字典
    print("函数内:", d)
my_dict = {"key": "value"}
print("原函数:", my_dict)
test_mutable(my_dict)
print("函数外:", my_dict)  # 被修改了！

a = 5      # 创建对象5，a引用它
b = a      # b也引用同一个对象5
b = 10     # 创建新对象10，b引用10，a仍然引用5
print(a, b)

# 重新赋值 VS 修改内容
def revalue_modify(lst):
    lst.append(4)   # 修改原对象 ✅ 影响外部
    lst=[7,8,9]     # 修改原对象 ✅ 影响外部
    print(lst)
my_list = [1, 2, 3]
revalue_modify(my_list)
print(my_list)  # [1, 2, 3, 4] 不是 [7, 8, 9]

# 默认参数陷阱 lst=[] vs lst=None
"""
内存行为：
    定义时创建：[] 在函数定义时就被创建并存储在内存中
    共享引用：所有不传参的调用都共享同一个列表对象
    累积修改：每次调用都在同一个列表上操作
"""
def bad_function(lst=[]):  # 默认参数在定义时创建一次
    lst.append(1)
    return lst
print(bad_function())  # [1]
print(bad_function())  # [1, 1]

"""
内存行为：
    None是单例：None 是全局唯一的，不占用额外内存
    运行时创建：新列表在每次函数调用时创建
    独立对象：每次调用都使用独立的列表对象
"""
def good_function(lst=None):
    if lst is None:
        lst = []  # 每次调用创建新列表
    lst.append(1)
    return lst
print(good_function())  # [1]
print(good_function())  # [1]

"""
特性	lst=[] (错误)	lst=None (正确)
创建时机	函数定义时	函数调用时
内存占用	始终占用	    按需分配
对象共享	所有调用共享	每次调用独立
线程安全	不安全	    安全
可预测性	低	        高
记住黄金法则：永远不要用可变对象作为函数默认参数，总是使用 None 并在函数内部创建新对象
"""

# 函数返回值
"""
Python函数返回的是对象引用：
    不可变对象：返回引用，但由于不可变性，表现得像返回值
    可变对象：返回引用，可以直接修改原对象
    没有性能开销：返回大对象时不会拷贝数据
    引用计数管理：自动处理内存管理
"""
# 如果需要COPY，显示操作
import copy

def return_shallow_copy():
    original = [[1, 2], [3, 4]]
    return original.copy()  # 浅拷贝

def return_deep_copy():
    original = [[1, 2], [3, 4]]
    return copy.deepcopy(original)  # 深拷贝

# 获取拷贝
shallow_result = return_shallow_copy()
deep_result = return_deep_copy()

print("初始状态:")
print(f"浅拷贝结果: {shallow_result}")  # [[1, 2], [3, 4]]
print(f"深拷贝结果: {deep_result}")    # [[1, 2], [3, 4]]

# 修改原始数据（注意：这里我们无法直接修改函数内的original）
# 浅拷贝 vs 深拷贝: 如果后续修改了原始对象的内部元素，浅拷贝的对象也会被修改，而深拷贝的不会
original_data = [[1, 2], [3, 4]]
shallow_copy = original_data.copy()    # 浅拷贝
deep_copy = copy.deepcopy(original_data)  # 深拷贝

print("\n修改原始数据内部元素前:")
print(f"原始数据: {original_data}")
print(f"浅拷贝: {shallow_copy}")
print(f"深拷贝: {deep_copy}")

# 关键操作：修改原始数据的内部元素
original_data[0][0] = 99  # 修改第一个列表的第一个元素
original_data[1].append(5)  # 在第二个列表添加元素

print("\n修改原始数据内部元素后:")
print(f"原始数据: {original_data}")   # [[99, 2], [3, 4, 5]]
print(f"浅拷贝: {shallow_copy}")      # [[99, 2], [3, 4, 5]] 😱 也被修改了！
print(f"深拷贝: {deep_copy}")         # [[1, 2], [3, 4]] ✅ 保持不变