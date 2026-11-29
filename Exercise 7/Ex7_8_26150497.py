'''Define a function Find_all() that accepts a filename and returns a dictionary containing the frequency of each word in the file.'''

def Find_all():
    fi=input("Enter file name")
    f=open(fi,"r")
    d={}
    s=f.read()
    t=s.split()
    for i in t:
        if i not in d :
            d[i]=1
        else:
            d[i]+=1
    return(d)
print(Find_all())
