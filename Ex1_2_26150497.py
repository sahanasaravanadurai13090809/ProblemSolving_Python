shape=input("Enter shape")

if shape=="square":
    s=float(input("Enter side"))
    ps=float(4*s)
    ars=float(s*s)
    print("Perimeter :" , ps)
    print("Area :" , ars)
if shape=="rectangle":
    l=float(input("Enter length"))
    b=float(input("Enter breadth"))         
    pr=float(2*(l+b))
    arr=float(l*b)
    print("Perimeter :" , pr)
    print("Area :" , arr)
if shape=="triangle":
    h=float(input("Enter height"))
    ba=float(input("Enter base") )    
    art=float (0.5*h*ba)
    print("Area :" , art)
                  
                  
