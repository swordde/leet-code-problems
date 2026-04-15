def lolw(str):
    s = ""
    print(str)
    for i  in range(len(str)-1,-1,-1):
         print(str[i])
         if (str[i]== " "):
             if (s==""):
                 continue
             else:
                    print(a)
                    return len(s)
         else:

             s += str[i]
             if (i==0):
                 return len(s)

s = "a"
p = lolw(s)
print(p)
