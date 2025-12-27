import sys

# iterator
list = [1,2,3,4,5,6,7,8,9]
it = iter(list)
print(f"""first element:{next(it)}""")
for i in it:
    print(i)

print(' ---------- iter class -----------')
class MyNumbers:
    def __iter__(self):
        self.a = 1
        return self
    def __next__(self):
        x = self.a
        self.a += 1
        if x <= 5:
            return x
        else:
            return x

myClass = MyNumbers()
myIter = iter(myClass)
print(next(myIter))
print(next(myIter))
print(next(myIter))
print(next(myIter))
print(next(myIter))


print(' ---------- generator -----------')
# yield 用于定义生成器函数，生成器函数是一种特殊的函数，可以在迭代过程中逐步产生值，而不是一次性返回所有结果
# 生成器是一个返回迭代器的函数，只能用于迭代操作，更简单点理解生成器就是一个迭代器
def countdown(n):
    while n > 0:
        yield n
        n -= 1

generator = countdown(5)

print(next(generator))
print(next(generator))
print(next(generator))

for value in generator:
    print(value)

# 用yield 实现斐波那契数列
def fibonacci(n):
    a, b, counter = 0, 1, 0
    while True:
        if (counter > n):
            return
        yield a
        a, b = b, a+b
        counter += 1
f = fibonacci(10)

while True:
    try:
        print(next(f), end=" ")
    except StopIteration:
        sys.exit()
