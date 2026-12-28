def f1(num):
    sum=0
    #234
    while num>0:
        dig=num%10 #23%10 %10  2
        sum=sum+dig  #4 #3  #7  #9
        num=num//10  #23.4 23 23//10  2.3  9//10
    return sum



    


num=int(input("enter a number"))
ans=f1(num)
print(f"the addition of all digit is {ans}")