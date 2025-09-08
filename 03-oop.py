class Counter:
    counter = 0

    def __init__(self):
        Counter.counter += 1
        self.save_counter = Counter.counter # object state

print(Counter.counter)
c1 = Counter()
c2 = Counter()
c3 = Counter()

print(Counter.counter)
print(Counter.save_counter)
print(c1.counter, c1.save_counter)
print(c2.counter, c2.save_counter)
print(c3.counter, c3.save_counter)



