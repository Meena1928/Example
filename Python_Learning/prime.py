print("----Prime number or not----")

num = int(input("Enter a number: "))

if num <= 1:
    print("Not a valid number")

else:
    for i in range(2, num):
        if num % i == 0:
            print("Not a Prime Number")
            break
    else:
        print("Prime Number")
        