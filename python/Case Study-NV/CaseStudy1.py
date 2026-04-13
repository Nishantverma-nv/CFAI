cfai=int(input("enter cfai marks"))
mathAi=int(input("enter math marks"))
dsa2=int(input("enter dsa marks"))
backend=int(input("enter backend marks"))
language=int(input("enter language marks"))
total=cfai+mathAi+dsa2+backend
average=total/5

if average>90:
    print("A grade")
elif average>80:
    print("B grade")
elif average>70:
    print("C grade")
elif average>60:
    print("D grade")
elif average>50:
    print("E grade")
elif average>40:
    print("F grade")
else:
    print("Fail")