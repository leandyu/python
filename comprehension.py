from future.types import newdict

# 列表推导式
names = ['bob','Tome', 'Jerry', 'Smith']
new_names= [name.upper() for name in names if len(name)>3]
print(new_names)

# dict comprehension - python 3.7之后字典是有序的
listDemo = ['google', 'runoob', 'Taobao']
newDict = {key:len(key) for key in listDemo}
print(newDict)

dic = { x:x**2 for x in (2,4,6) }
print(dic)

# 集合式推导 -- set 是无序且唯一
setDemo = {i**2 for i in (3,4,5) }
print(setDemo)