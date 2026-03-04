for a in range(1,6):
    print(f"stduent detail{a}")

    St_ID=int(input("Enter the ID"))
    St_Name=input("Enter the Name")
    Marks1=int(input("Enter the Marks1"))
    Marks2=int(input("Enter the Marks2"))
    Marks3=int(input("Enter the Marks3"))
    Total=Marks1 + Marks2 + Marks3
    Average=Total/3
    if Marks1<35 or Marks2<35 or Marks3<35:
        if Marks1<35 and Marks2<35 and Marks3<35:
            Grade="failed in all Subject"
        elif Marks1<35 and Marks2<35:
            Grade="failed in 1 and 2"
        elif Marks1<35 and Marks3<35:
            Grade="failed in 1 and 3"
        elif Marks2<35 and Marks3<35:
            Grade="failed in 2 and 3"
        elif Marks1:
            Grade="failed in 1"
        elif Marks2:
            Grade="failed in 2"
        else:
            Grade="failed in 3"
    else:
        if Total >= 275:
            Grade="A"
        elif Total<=274 and Total>=250:
            Grade="B"
        else:
            Grade="C"
    print(St_ID,St_Name,Marks1,Marks2,Marks3,Total,Average,Grade)

    for a in range(1,11):
        print(a,end="")
        print()
        print("xyz")








        