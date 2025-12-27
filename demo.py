from sympy.tensor.tensor import tensor_indices

print("Hello world")

"""
主要区别对比表

特性 	list (列表)	    dictionary (字典)	set (集合)	    tuple (元组)
可变性	可变	            可变	                可变	            不可变
有序性	有序	            有序(Python 3.7+)	无序	            有序
语法	    [元素]	        {键:值}	            {元素}	        (元素,)
元素类型	任意类型	        键值对	            唯一元素	        任意类型
索引访问	支持(通过位置)	支持(通过键)	        不支持	        支持(通过位置)
重复元素	允许	            键不可重复	        不允许	        允许
哈希性	不可哈希	        不可哈希	            元素必须可哈希	可哈希(若元素可哈希)
内存效率	较低	            较低	                较高	            最高
使用场景	有序数据集合	    键值映射	            去重、集合运算	固定数据、字典键

"""

# tup -- 跟list一样，但不能修改内容
tup1 = ('google', 'runoob', 1997, 2000)
tup2 = "a","b","c"
tup3 = (1,2,3,4)
print(type(tup2), tup1[0:2], tup1[-2], max(tup3), len(tup2), tuple(tup1))

# dict 一种可变窗口在模型是，可存储任意类型对象， 保存格： key:value
# key必须唯一，但value不必
tinydict = {"name":"runoob", "age":123, 'url':'www.runoob.com'}
print(tinydict, len(tinydict), type(tinydict), tinydict["name"], tinydict["age"], tinydict["url"])
print(f'str(dict(tinydict)): {str(tinydict)}')

tinydict['type']='computer'
print(f" after add element type=computer: {tinydict}")

del tinydict['url']
print(f" after del element url: {tinydict}")

tinydict.clear()
print(f" after clear all elements: {tinydict}")

del tinydict


# set
