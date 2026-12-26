#Write a program which accept one number and print all odd number till that  number

def odd(num):
    for i in range(1,num+1,2):
        print(i,end="")

def main():
    num=int(input("Entet the Number:"))

    odd(num)

if __name__=="__main__":
 main()