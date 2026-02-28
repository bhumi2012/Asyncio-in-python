import threading

chai_stock = 0

def restock():
    global chai_stock
    for _ in range(200000):
        chai_stock += 1

threads = [ threading.Thread(target=restock) for _ in range(2)]

for s in threads: s.start()
for s in threads: s.join()

print("Chai stock: ", chai_stock)
