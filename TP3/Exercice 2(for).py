import time

n = int(input("Please enter a full positive n : "))
while n < 0:
    n = int(input("Error, incorrect data, n MUST be positive, please type again : "))

print("Timer enabled (for variant) :")

for i in range(n, -1, -1):
    print(i)
    time.sleep(1)
