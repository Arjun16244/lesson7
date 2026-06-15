print("Enter marks obtained in 5 subjects")

mark1=int(input())
mark2=int(input())
mark3=int(input())
mark4=int(input())
mark5=int(input())
tot=mark1+mark2+mark3+mark4+mark5
avg=int(tot / 5)

validrange = range(0,100)

if avg not in validrange:
    print("invalid input")

elif avg in range(91, 100):
    print("your grade is A1")
elif avg in range(81, 91):
    print("your grade is A2")
elif avg in range(71, 81):
    print("your grade is B1")
elif avg in range(61, 71):
    print("your grade is B2")
elif avg in range(51, 61):
    print("your grade is C1")
elif avg in range(41, 51):
    print("your grade is C2")
elif avg in range(33, 41):
    print("your grade is D")
elif avg in range(21, 33):
    print("your grade is E1")
elif avg in range(0, 21):
    print("your grade is E2")




