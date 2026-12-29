#Write a program which accepts one number and prints multiplication table of that number 

def multiplication_table(num):
    for i in range(1,11
                   ):
        print(num*i,end="")
        print()

def main():
        num=int(input("enter the number:"))
        print(multiplication_table(num))

if __name__=="__main__":
    main()
