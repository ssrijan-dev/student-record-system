data={}
def add_stud():
    name=input("Enter Name:")
    marks=int(input("Enter Marks:"))
    data[name]=marks
    print("Data Added Successfulyy!")
def view_stud():
    if len(data.keys())==0:
        print("No data available to display!")
    else:
        for i in data.keys():
            print(i,"-",data[i])

def search():
    inp=input("Enter Name to Search :")
    if inp in data:
        print("Found!")
        print("Marks:",data.get(inp))
    else:
        print("Data Not Found!")

while True:
    print("  ***  Student Record System  ***  ")
    print("  1.Add Srudents")
    print("  2.View Students")
    print("  3.Search Students")
    print("  4.Exit")

    ch=int(input("Enter Your Choice(1/2/3/4):"))
    if ch==1:
        add_stud()
    elif ch==2:
        view_stud()
    elif ch==3:
        search()
    elif ch==4:
        break
    else:
        print("Invalid Input")