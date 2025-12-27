# regular expression

import re

#-------re.match-------
# re.match - 尝试从字符串的起始位置匹配一个模型，如果不是起始位置匹配成功的话，返回none
# re.match(pattern, string, flags=0)
# pattern - 匹配的正则表达式
# string  - 要柳丁的字符串
# flags   - 标志位，用于控制正则表达式的匹配方式，如是否区分大小写
# group   - 匹配对象函数来获取匹配表达式
# case 1
print(re.match('www', 'www.runoob.com').span())
print(re.match('com', 'www.runoob.com'))

# case 2
line = "Cats are smarter than dogs."
# .*    表示任意匹配换行符 （\n、\r）之外的任何单个或多个字符
# (.*?) 表示“非贪婪”模型，只保存第一个匹配到的子串
# ()    表示一个捕获组
# (?:pattern)  不是捕获组
matchObj = re.match(r'(.*) are (.*?) (?P<subject>.*) (.*)', line, re.M|re.I)
if matchObj:
    print("matchObj.group() :", matchObj.group())
    print("matchObj.group(1):", matchObj.group(1))
    print("matchObj.group(2):", matchObj.group(2))
    print("matchObj.group(3):", matchObj.group('subject'))
    print("matchObj.group(4):", matchObj.group(4))
else:
    print("nomatch")


#-------re.search-------
# 扫描整个字符串并返回第一个成功的匹配
# !/usr/bin/python3
print(re.search('www', 'www.runoob.com').span())  # 在起始位置匹配
print(re.search('com', 'www.runoob.com').span())  # 不在起始位置匹配
line = "Cats are smarter than dogs"
searchObj = re.search(r'(.*) are (.*?) .*', line, re.M | re.I)
if searchObj:
    print("searchObj.group()  : ", searchObj.group())
    print("searchObj.group(1) : ", searchObj.group(1))
    print("searchObj.group(2) : ", searchObj.group(2))
else:
    print("Nothing found!!")

line = "Cats are smarter than dogs"
matchObj = re.match(r'dogs', line, re.M | re.I)
if matchObj:
    print("match --> matchObj.group() : ", matchObj.group())
else:
    print("No match!!")
matchObj = re.search(r'dogs', line, re.M | re.I)
if matchObj:
    print("search --> matchObj.group() : ", matchObj.group())
else:
    print("No match!!")


#-------re.sub-------
# 替换字符串的匹配项
# re.sub(pattern, repl, string, count=0, flags=0)
phone = '2004-959-559 # 这是一个电话号码'
num = re.sub(r'#.*$', "", phone)
print("电话号码: ", num)
num = re.sub(r'\D', "", num)
print("电话号码: ", num)

def double(matched):
    value = int(matched.group('value'))
    return str(value * 2)
s= 'A23G5HFD567'
print(re.sub('(?P<value>\d+)', double, s))  #\d+匹配的连续的完整数字


#-------re.compile-------
# 用于编译正则表达式，生成一个正则表达式(pattern)对象，供match()、search()使用
line = 'one12twothree34four'
pattern = re.compile(r'\d+')
m = pattern.match(line)
print(m)
m = pattern.match(line,3,10)
print(m)
m.group(0)
m.start(0)
m.end(0)
m.span(0)

pattern = re.compile(r'([a-z]+) ([a-z]+)', re.I)
m = pattern.match("Hello World Wide Web")
print(m)


#-------re.findall-------
# 在字符串中找到正则表达式匹配的所有子串，并返回一个列表； 如果有多个匹配模型，则返回元组列表
result1 = re.findall(r'\d+', 'runoob 123 google 456')
pattern = re.compile(r'\d+')
result2 = pattern.findall( 'runoob 123 google 456')
result3 = pattern.findall('run88oob123google456',0,10)
print(result1)
print(result2)
print(result3)


#-------re.finditer-------
# 在字符串中找到正则表达式所匹配的所有子串，并把它们作为一个迭代器返回
it = re.finditer(r"\d+","12a32bc43jf3")
for match in it:
    print(match.group())



#-------re.split-------
# 按照能够匹配的子串将字符串分割后返回列表
print(re.split('\W+', 'runoob, runoob, runoob.'))


pattern = re.compile(r'apple', flags=re.IGNORECASE)
result = pattern.match('Apple')
print(result.group())  # 输出: 'Apple'

pattern = re.compile(r'a.b', flags=re.DOTALL)
result = pattern.match('a\nb')
print(result.group())  # 输出: 'a\nb'

print(locals())
print(globals())