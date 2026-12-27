"""
Created on Sat Dec 26 19:47:24 2026

@Ega: Ravshanov Ravshan

Vazifalar ishlash
"""
print('1-vazifa')
a = ism = input('Ismingizni kiriting: ')
b = t_yil= int(input('Tug`ilgan yilingizni kiriting: '))
c = 2026-t_yil #(a)
print(f"Asslomu alaykum {a}. Siz {c} yoshdasiz")

print('2-vazifa')
a = butun_son = int(input('Butun son kiriting: '))
if a%2 ==1:
    print('Toq son')
else:
    print('Juft son')

print('3-vazifa')
n = int(input('Son kiriting: '))
yigindi=0
for son in range(1, n+1):
    yigindi=yigindi + son
print(f"1 dan {n}gacha sonlar yig`indisi: {yigindi}")

print('4-vazifa')
shaharlar = ["Toshkent", "Qarshi", "Samarqand", "Buxoro"]
shaharlar.append("Xiva")
for i, shahar in enumerate(shaharlar, start=1):
    print(f"{i}. {shahar}")