def fibonacci_less_than(n):
    if(n==1):
        return [0]
    a=0
    b=1
    s=0
    x=[]
    x.append(a)
    x.append(b)
    while(True):
        s=a+b
        if(s>=n):
            break
        x.append(s)
        a=b
        b=s
    return x