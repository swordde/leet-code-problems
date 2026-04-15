def plusone(nums):


    for i in range(len(nums)-1, -1,-1):


        if (nums[i]==9):

            nums[i] = 0

            if (i==0):

                nums.insert(0,1)
                return nums
        else:

            nums[i]= nums[i]+1
            return nums

nums=[9,9,9,9,9,9,9,9,9,9,9]
arr=[ 1,22321,9]
i=plusone(arr)
p=plusone(nums)
print(p)
print(i)
