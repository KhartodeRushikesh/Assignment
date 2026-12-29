#Write a program which accepts one number and prints revers of that number
def SumDigit(No):
    Sum=0

    while No >0:
        Digit = No % 10
        Sum= Sum + Digit
        No=No
        print("sum of Digit:",Sum)

def main():
    No=int(input("Enter The Number:"))
    SumDigit(No)


if __name__=="__main__":
    main()