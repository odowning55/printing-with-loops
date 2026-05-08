# 1
def loop_printing_1():
    for i in range(6):
        print("0 1 2 3 4 5 6 7 8 9")

# 2
def loop_printing_2():
    for i in range(10):
        print((str(i) + " ") * 10)

# 3
def loop_printing_3():
    concatenator = ""
    for i in range(10):
        concatenator = concatenator + str(i) + " "
        print(concatenator)

# 4
def loop_printing_4():
    for i in range(10):
        main_computation = "  " * i
        for n in range(10 - i):
            main_computation = main_computation + str(n) + " "
        print(main_computation)

# 5
def loop_printing_5():
    base_number = 10
    for i in range(9):
        main_computation = ""
        base_number = base_number + i
        for n in range(i+1):
            main_computation = main_computation + str(base_number + n) + " "
        print(main_computation)

# --------------------------------------------------------------------------- #

loop_printing_1()
print()
loop_printing_2()
print()
loop_printing_3()
print()
loop_printing_4()
print()
loop_printing_5()
