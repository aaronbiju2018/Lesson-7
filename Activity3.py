print("Enter your subject marks:")
mrk1=int(input())
mrk2=int(input())
mrk3=int(input())
mrk4=int(input())
mrk5=int(input())

tot=mrk1+mrk2+mrk3+mrk4+mrk5
avg=int(tot/5)

validrange = range(0,101)

if avg not in validrange:
    print('invalid input')

elif avg in range(80,101):
    print('A Grade')
elif avg in range(60,80):
    print('B Grade')
elif avg in range(41,60):
    print('C Grade')
elif avg in range(0,41):
    print('Failed')
