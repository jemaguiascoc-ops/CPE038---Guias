
from collections import deque

# Given data
customers = ['C1', 'C2', 'C3', 'C4', 'C5', 'C6']
actions = ['type A', 'type B', 'bold', 'type C', 'delete']
orders = ['coffee', 'tea', 'coffee', 'bread', 'coffee', 'tea']
log = ['U3', 'U1', 'U3', 'U2', 'U1', 'U4']


# 1. Queue
print("QUEUE")

queue = deque(customers)

for i in range(3):
    served = queue.popleft()
    print("Served:", served)

print("Still waiting:", list(queue))


# 2. Stack
print("\nSTACK")

stack = []

for action in actions:
    stack.append(action)

for i in range(3):
    stack.pop()

print("Remaining actions:", stack)


# 3. Dictionary
print("\nDICTIONARY")

order_count = {}

for item in orders:
    order_count[item] = order_count.get(item, 0) + 1

for item, count in order_count.items():
    print(item, ":", count)


# 4. Set
print("\nSET")

unique_visitors = sorted(set(log))

print("Unique visitors:", unique_visitors)
