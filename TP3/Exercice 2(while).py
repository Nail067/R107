import time

n = int(input("Please enter a full positive n number : "))
while n < 0:
    n = int(input("Error, incorrect data,n MUST be positive, please type again : "))

print("Timer enabled (while variant) :")

i = n
while i >= 0:
    print(i)
    time.sleep(1)
    i -= 1
