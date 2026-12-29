#Write a program which accepts one number and checks whether it is prime or not

def ChkPrime(Num):
    count=0
    for i in range(1,Num+1):
      if Num % i == 0 :
        count=count+1

    if count==2:
        print("is prime:")

    else:
        print("is not prime:")

def main():

    Num=int(input("Enter the Number:"))
    ChkPrime(Num)

if __name__=="__main__":
       main()

    