#ARRAY ANALYZER
import numpy as np
numbers=list(map(int,input("enter coma spearted 10 integers:").split(',')))
if(len(numbers)!=10):
  print("less numbers given as input from what was asked to give")
arr=np.array(numbers)
print("----------------------")
print("----------------------")
print("    ARRAY ANALYZER    ")
print("----------------------")
print("----------------------")
def main():
   print("1.Display Array")
   print("2.Add Array")
   print("3.subtract Array")
   print("4.multiply by a number")
   print("5.divide by a number")
   print("6.show statistics")
   print("7.show even nos")
   print("8.show odd nos")
   print("9.show numbers greater than X")
   print("10.show numbers between X and Y")
   print("11.create view")
   print("12.create copy")
   print("13.exit")
   print("---------------------------")
   print("---------------------------")
def Display_Array():
  print("array is:",arr)
  print("---------------x---------------")
def Add_Array():
  num=int(input("enter a number to add:"))
  print(arr+num)
  print("---------------x---------------")
def Subtract_Array():
  num=int(input("enter a number to subtract:"))
  print(arr-num)
  print("---------------x---------------")
def Multiply_Array():
  num=int(input("enter a number to multiply:"))
  print(arr*num)
  print("---------------x---------------")
def Divide_Array():
  num=int(input("enter a number to divide:"))
  print(arr/num)
  print("---------------x---------------")
def show_statistics():
     print("1.Sum")
     print("2.mean")
     print("3.max")
     print("4.min")
     print("5.standard deviation")
     print("6.argument maximum")
     print("7.argument minimum")
     print("8.Shape")
     print("9.size")
     print("10.dimensions")
     print("11.datatype")
     ch=int(input("enter a choice:"))
     if(ch==1):
       print("sum of array is:",arr.sum())
       print("---------------x---------------")
     elif(ch==2):
       print("sum of array is:".arr.mean())
       print("---------------x---------------")
     elif(ch==3):
       print("maximum of an array is:",arr.max())
       print("---------------x---------------")
     elif(ch==4):
       print("minimum of an array is:",arr.min())
       print("---------------x---------------")
     elif(ch==5):
       print("standard deviation is:",arr.std())
       print("---------------x---------------")
     elif(ch==6):
       print("argument maximum is:",arr.argmax())
       print("---------------x---------------")
     elif(ch==7):
       print("argument minimum is:",arr.argmin())
       print("---------------x---------------")
     elif(ch==8):
       print("shape is:",arr.shape)
       print("---------------x---------------")
     elif(ch==9):
       print("size is:",arr.size)
       print("---------------x---------------")
     elif(ch==10):
       print("array dimensions:",arr.ndim)
       print("---------------x---------------")
     elif(ch==11):
       print("array datatype is:",arr.dtype)
       print("---------------x---------------")
def Even_Nos():
  print("even nos in array are:",arr[arr%2==0])
  print("---------------x---------------")
def Odd_Nos():
  print("odd nos in array are:",arr[arr%2!=0])
  print("---------------x---------------")
def Greater_Than():
    x=int(input("enter a number of your choice:"))
    print(arr[arr>x])
    print("---------------x---------------")
def Between_Nos():
    a=int(input("enter the smaller number:"))
    b=int(input("enter the larger number:"))
    print("array between",a,b,"is:",arr[(arr>a)& (arr<b)])
    print("---------------x---------------")
def View():
  view=arr.view()
  view[0]=20
  print('View:',view)
  print("---------------x---------------")
def Copy():
    copy=arr.copy()
    copy[1]=100
    print("original array is:",arr)
    print("copy is:",copy)
    print("---------------x---------------")
while True:
   main()
   choice=input("enter your choice:")
   c=int(choice)
   if(c==1):
     Display_Array()
   elif(c==2):
     Add_Array()
   elif(c==3):
     Subtract_Array()
   elif(c==4):
     Multiply_Array()
   elif(c==5):
     Divide_Array()
   elif(c==6):
     show_statistics()
   elif(c==7):
     Even_Nos()
   elif(c==8):
     Odd_Nos()
   elif(c==9):
     Greater_Than()
   elif(c==10):
     Between_Nos()
   elif(c==11):
      View()
   elif(c==12):
      Copy()
   elif(c==13):
    print("Exiting program")
    break
   else:
     print("INVALID CHOICE")
     print("---------------x---------------")
  
