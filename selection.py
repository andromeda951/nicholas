# nama = "Andromeda"

# if nama == "Andromeda":
#     print("hello andromeda")
#     print("hello andromeda")
    
# print("test")

# x = 4
# if x % 2 == 0:
#     print("genap")
#     print("genap")
# else:
#     print("ganjil")
#     print("ganjil")
    

x = 0
if x > 0:
    print("positif")
elif x < 0:
    print("negatif")
else:
    print("nol")


# relational operator
# == != > >= < <=

# logic operator untuk tipe data boolean
# and or not

print(True and True)    # True
print(True and False)   # False
print(False and True)   # False
print(False and False)  # False
print()
print(True or True)    # True
print(True or False)   # True
print(False or True)   # True
print(False or False)  # False
print()

print(not True)
print(not False)


# aricmatic operator untuk number
# + - * / // %


print()

x = 5
if x > 0 and x % 2 == 0:
    print("genap positif")
    print("genap positif")
elif x > 0 and x % 2 == 1:
    print("ganjil positif")
    print("ganjil positif")
elif x < 0 and x % 2 == 0:
    print("genap negatif")
    print("genap negatif")
elif x < 0 and x % 2 == 1:
    print("ganjil negatif")
    print("ganjil negatif")
else:
    print("nol")
    print("nol")
    
print()
# nested if
x = -6
if x > 0:
    if x % 2 == 0:
        print("Genap positif")
    else:
        print("Ganjil positif")
elif x < 0:
    if x % 2 == 0:
        print("Genap negatif")
    else:
        print("Ganjil negatif")
    print("test")
else:
    print("nol")

print("test2")