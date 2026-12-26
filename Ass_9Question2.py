#write a program which contain one function chkGreater()that accepts two number


No1 = int(input("Enter The First Number: "))
No2 = int(input("Enter The Second Number: "))

def chkGreater(No1, No2):
    if No1 > No2:
        print("Greater is:", No1)
    else:
        print("Greater is:", No2)

chkGreater(No1, No2)
