def binarywatch(lighton):



    result=[]

    for i in range(12):

        for j in range(60):


            if bin(i).count("1") + bin(j).count("j") == lighton:

                result.append(f"{i}:{j:02d}")
    return  result




i=binarywatch(1)


print(i)


