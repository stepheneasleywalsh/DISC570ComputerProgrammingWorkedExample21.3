# Method 1
for n in range(1, 11):
    print(n ** 2)

# Method 2
n = 1
while n <= 10:
    print(n ** 2)
    n += 1

# Method 3
n = 1
while True:
    if n > 10:
        break
    print(n ** 2)
    n += 1