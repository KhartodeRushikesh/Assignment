def display(No):
    for i in range(1,No+1):
        print(i,end="")

def main():
    print("Enter Number:")
    value=int(input())

    display(value)


if  __name__=="__main__":
    main()