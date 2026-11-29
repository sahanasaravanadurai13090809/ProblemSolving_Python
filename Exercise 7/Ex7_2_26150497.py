'''Define a function assignment_analyser() that accepts a filename and returns the total number of 
characters, words, and lines in assignment.txt'''

def assignment_analyser():
        c=0
        l=0
        x=0
        s1=input("Enter a file name")
        f=open(s1,"r")
        s=f.read()
        for i in s:
            if(i != '\n' and i != " "  ):
                c=c+1
        print("Total no. of characters : " , c)
        
        f.seek(0,0)
        sw=f.readlines()
        for i in sw:
            l=l+1
        print("Total no. of lines : " , l)

        sp=s.replace('\n'," ")
        sp=sp.split(" ")
        for j in sp:
            x+=1
        print("Total no. of words : " , x)
assignment_analyser()
