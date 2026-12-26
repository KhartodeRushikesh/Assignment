#write a program which accept  one number  and prints sum of frist N  natural numbers

def sum_natural(num):
 if num<0:
  return 0
 return num*(num+1)

def main():
 num=int(input("Enter Numbers:"))
 print(sum_natural(num))
 sum_natural(num)
if __name__=="__main__":
  main()
