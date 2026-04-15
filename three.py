def poli(x):
    s=str(x)
    rev =''.join(reversed(s))


    if (s==rev):
        return True
    else:
        return False




p=poli(10)
print(p)
