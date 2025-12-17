class MyQueue:
    def __init__(self):
         self.items = []
    
    def Is_empty(self):
         return len(self.items) == 0
    
    def enqueue(self , item):
         self.items.append(item)
         print(f"Da them: {item}")

    def dequeue(self):
         if self.Is_empty():
              return None
         return self.items.pop(0)
    
    def size(self):
         return len(self.items)
    
    def peek(self):
         if self.Is_empty():
              return None
         return self.items[0]
    

q = MyQueue()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

print(f"Lay ra : {q.dequeue()}")
print(f"Đầu hàng hiện tại: {q.peek()}")



         