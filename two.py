def pwt( n): 
    if(n>0):
        m=n    
        for i in range(m):
                if (n==1):
                    return True
                elif (n==0 or n==2):
                    return False
                else:
                    
                     if (n%3!=0):
                         return False
                     else:
                         n =n // 3
                         print(n)


    else:
            return False

i=pwt(1162261467)    
print(i)
