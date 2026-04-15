def rmd(nums):
    arr =[]
    x=nums[0]
    for i in range(len(nums)):
        for y in ( nums):

            print("x:",x)
            print("y:",y)
            if (x==y):
                

                y=y+1


            elif (y<x):
                arr.append(x)
                p= len(arr)
                return p                
            else:
                arr.append(x)
                x=y
                print(i)
                i= i+1
                y= y+1
                print("arr",arr)
nums=[1,1,2]

p=rmd(nums)
print(p)
