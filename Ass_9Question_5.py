#Write a program which accepts one number and check wheather it is divisible by 3 and 5

def chkDivisible(no):
    if no%3==0 and no%5==0:
        print("divisible by 3 and 5")
    else:
        print("not divisible by 3 and 5")

def main():
 no = int(input(("Enter The Number: ")))

 chkDivisible(no)

if __name__=="__main__":
       main()
       