#write a program which accepts  one numbers and prints binary equivalent

def main():
     num= int(input("Enter Number:"))
     binary=bin(num)[2:]

     print("binary equivalent:",binary)


if __name__=="__main__":
          main()
          