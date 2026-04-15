def ishappy(n):
    k=[]

    def happy(n):

        j=0

  

        print(k)
        for i in k:
            if (i==n):
                return False
        k.append(n)



        if(n == 1):

            return True
        elif(n== 0):
            return False

        else:

            d = []

            while n>0:

                d.append(n%10)
                n = n //10
                

            for i in d:
                j=j+i*i
            print(j)

            p=happy(j)
            return p
    l=happy(n)
    return l
n=2
i=ishappy(n)
print(i)






