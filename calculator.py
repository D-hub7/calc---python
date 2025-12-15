def add(n1,n2):
    return n1+n2
def sub(n1,n2):
    return n1-n2
def mul(n1,n2):
    return n1*n2
def div(n1,n2):
    try:
        return n1/n2
    except zerodivisionError:
        return "ERROR:DIVISION BY ZERO IS NOT ALLOWED"
print("PLEASE SELECT OPERATION -\n"
      "1.ADDITION\n"
      "2.SUBTRACTION\n"
      "3.MULTIPLICATION\n"
      "4.DIVISION\n")
select=int(input("SELECT OPERATION(1-4):"))
n1=int(input("ENTER THE FIRST NUMBER:"))
n2=int(input("ENTER THE SECOND NUMBER:"))
if select==1:
    print(n1,"+",n2,"=",add(n1,n2))
elif select==2:
    print(n1,"-",n2,"=",sub(n1,n2))
elif select==3:
    print(n1,"*",n2,"=",mul(n1,n2))
elif select==4:
    print(n1,"/",n2,"=",div(n1,n2))
else:
    print("INVALID INPUT")
