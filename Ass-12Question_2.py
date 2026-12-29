
def factor(no):
    for i in range(1,no+1):
        if no % i == 0 :
            print(i,end="")
def main():
    print("Enter Number:")
    value=int(input())
    factor(value)

if __name__=="__main__":
        main()