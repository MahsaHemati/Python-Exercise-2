n = int(input("Enter number of terms: "))

a = 0
b = 1
count = 0

while count < n:
    print(a, end=", " if count < n - 1 else "")
    c = a + b
    a = b
    b = c
    count += 1
