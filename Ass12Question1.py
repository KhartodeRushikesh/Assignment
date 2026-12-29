def chkvowel(ch):
    
    if ch in ('a','e','o','u'):
         print(" is vowel:")

    else:
         print("cosonant:")
    
def main():
   print("Enter the ch")
   value=input()

   chkvowel(value)
if __name__=="__main__":
    main()