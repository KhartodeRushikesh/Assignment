 #write a program  which is accepts  one number  and  prints all even and  odd number till that 
def even(nums):
    for i in range(2,nums+1,2):
        print(i,end="")
        
def main():
            nums=int(input("Enter The Number:"))
            

            even(nums)

if __name__=="__main__":
 main()
