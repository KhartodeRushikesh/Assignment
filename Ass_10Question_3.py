#write a program which accepts one number and  prints factorial of that number
def factorial(num):
    Result=1
    for i in range(2, num+1):
      Result *=i

    return Result

def main():
    num = int(input("Enter The Number:"))
    print(factorial(num))

    factorial(num)
if __name__=="__main__":
   main()