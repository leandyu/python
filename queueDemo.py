import queue
import threading

# fifo 队列
q = queue.Queue()
q.put(1)
q.put(2)
q.put(3)
print("fifo queue .................")
print(q.get())
print(q.get())
print(q.get())

# lifo 队列
q = queue.LifoQueue()
q.put(1)
q.put(2)
q.put(3)
print("lifo queue .................")
print(q.get())
print(q.get())
print(q.get())

# priorityQueue
q = queue.PriorityQueue()
q.put(1, 'first priority')
q.put(3, 'third priority')
q.put(2, 'second priority')
print("priority queue .................")
print(q.get())
print(q.get())
print(q.get())
print(q.qsize())
print(q.empty())
try:
    print(q.get(block=True, timeout=1))
except queue.Empty:
    print("Queue is empty")


# producer & consumer
import time
print("producer / consumer queue .................")
q = queue.Queue()
def producer(q):
    for i in range(10):
        q.put(i)
        time.sleep(1)

def consumer(q):
    while True:
        item = q.get()
        if item is None:
            print("Consumer Queue is empty")
            break
        print(f'Consumer: {item}')
        q.task_done()

producer_thread = threading.Thread(target=producer, args=(q,))
producer_thread.start()

consumer_thread = threading.Thread(target=consumer, args=(q,))
consumer_thread.start()

producer_thread.join()
q.join()

q.put(None)
consumer_thread.join()
