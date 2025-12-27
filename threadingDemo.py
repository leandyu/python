# python3 线程中常用的两个模块为: # _thread 和 threading
# _thread.start_new_thread ( function, args[, kwargs] )


# import _thread
# import time
# import signal
# import sys
#
# def signal_handler(sig, frame):
#     print("signal received")
#     sys.exit(0)
#
# def print_time(threadName, delay):
#     count = 0
#     while count < 5:
#         time.sleep(delay)
#         count += 1
#         print("%s : %s" % (threadName, time.ctime(time.time())))
#
# try:
#     _thread.start_new_thread(print_time, ("Thread-1", 2))
#     _thread.start_new_thread(print_time, ("Thread-2", 4))
# except Exception as e:
#     print("Error: unable to start thread")
#
# while 1:
#     signal.signal(signal.SIGINT, signal_handler)
#     pass


# threading
    # start : 启动线程，将调用线程的run方法
    # run   : 线程在此方法中定义要执行的代码
    # join  : 等待线程终止，默认情况下会一直阻塞， 如果指定了timeout参数，则最多等待timeout秒
import threading
import time

print("thread ................................")
exitFlag = 0
class MyThread(threading.Thread):
    def __init__(self, threadID, name, delay):
        threading.Thread.__init__(self)
        self.threadID = threadID
        self.name = name
        self.delay  = delay
    def run(self):
        print("Starting " + self.name)
        print_time(self.name, self.delay, 5)
        print("Exiting " + self.name)

def print_time(threadName, delay, counter):
    while counter:
        if exitFlag:
            threadName.exit()
        time.sleep(delay)
        print("%s: %s" % (threadName, time.ctime(time.time())))
        counter -= 1

thread1 = MyThread(1, "Thread-1", 1)
thread2 = MyThread(2, "Thread-2", 2)

thread1.start()
thread2.start()
thread1.join()
thread2.join()

print("Exiting Main Thread")


# 线程同步
#
print("thread synchronize ......................")

class MyThread(threading.Thread):
    def __init__(self, threadID, name, delay):
        threading.Thread.__init__(self)
        self.threadID = threadID
        self.name = name
        self.delay  = delay
    def run(self):
        print("Starting " + self.name)
        threadLock.acquire()
        print_time(self.name, self.delay, 3)
        threadLock.release()

def print_time(threadName, delay, counter):
    while counter:
        time.sleep(delay)
        print("%s: %s" % (threadName, time.ctime(time.time())))
        counter -= 1

threadLock = threading.Lock()
threads = []

thread1 = MyThread(1, "Thread-1", 1)
thread2 = MyThread(2, "Thread-2", 2)

thread1.start()
thread2.start()
threads.append(thread1)
threads.append(thread2)

for t in threads:
    t.join()

print("Exiting Main Thread")