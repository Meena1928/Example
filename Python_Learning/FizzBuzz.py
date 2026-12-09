print("----FIZZ BUZZ----")
#number divisible by both 3 and 5
for i in range(1,16):
    if i%3==0 and i%5==0 : 
        print("FizzBuzz")
    elif i%3==0 : #if number divisible by 3
        print("Fizz")
    elif i%5==0 : #if number divisible by 3
        print("Buzz")
    else :
        print(i)
    