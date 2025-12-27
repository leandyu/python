class people:
    name = ""
    age = 0
    sex = "男"
    __hobbie = "篮球"  # 私有属性
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def speak(self):
        print("%s 说: 我 %d 岁" %(self.name,self.age))
        self.__sex()

    def __sex(self): # 私有方法
        print("%s 说: 我 %d 岁, 性别 %s。" % (self.name, self.age, self.sex))

class student(people):
    grade = ''
    def __init__(self, name, age, grade):
        people.__init__(self, name, age)
        self.grade = 9
    def speak(self):
        print("%s 说: 我 %d 岁了，我在读 %d 年级"%(self.name,self.age,self.grade))

p = people('ken', 20 )
p.speak()

s = student('ken', 20, 3 )
s.speak()
