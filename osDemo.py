import os

print("os.getcwd() :", os.getcwd())
os.chdir("/Users/jz")
print("os.chcwd()  :", os.getcwd())
print("os.listdir():",os.listdir())
print("os.getenv() :",os.getenv("HOME"))