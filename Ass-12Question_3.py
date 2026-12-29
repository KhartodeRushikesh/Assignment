def arthimetics(A,B):
    print("addition is:",A+B)
    print("subatraction is:",A-B)
    print("multiplcation is:",A*B)
    if B !=0:
        print("division  is:",A/B)
    else:
     print("division not possible:")

def main():
   print("Enter The Frist Number")
   A=int(input())

   print("Enter The Second number ")
   B=int(input())

   arthimetics(A,B)

if  __name__=="__main__":
   main()