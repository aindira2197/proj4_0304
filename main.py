print("➕ Oddiy kalkulyator")

a = float(input("Birinchi son: "))
b = float(input("Ikkinchi son: "))

print("Amallar: +  -  *  /")
op = input("Amalni tanlang: ")

if op == "+":
    print("Natija:", a + b)
elif op == "-":
    print("Natija:", a - b)
elif op == "*":
    print("Natija:", a * b)
elif op == "/":
    if b != 0:
        print("Natija:", a / b)
    else:
        print("❌ 0 ga bo‘lish mumkin emas")
else:
    print("❌ Noto‘g‘ri amal")
