num1 = float (input("inter first number"))
num2 = float (  input("iner second number"))
oparation = input ("choose oparation ( + ,-,*,/) :")
if  oparation == "+":
    print ("resault" ,num1+num2)
elif oparation == "-":
   print ("resault" ,num1-num2)

elif  oparation == "*":
 print ("resault" ,num1* num2)
elif oparation == "/":
   if num2 != "0":
      print ("resault" , num1 /num2)
   else: print ("arror: cannot divide by zero")
else:
   print("error: invalid operation")