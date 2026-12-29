#Write a program which accepts marks  and Display grade

def main():
    marks=float(input("Enter Marks:"))

    if marks>=75:
        print("Distinaction")
    elif marks>=60:
        print("Frist class")
    elif marks>=50:
        print("Second class")
    else:
        print("Fail")

if __name__=="__main__":
        main()    
    