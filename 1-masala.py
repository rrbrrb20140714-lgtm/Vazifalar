n = int(input("N sonini kiriting: "))
yigindi = 0

for i in range(1, n + 1):
    if i % 2 == 0:
        yigindi += i

print("Yig'indi:", yigindi)
