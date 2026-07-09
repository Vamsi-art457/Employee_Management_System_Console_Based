import os
import csv
#create csv file if does'nt exit and insert columns to CSV.
FILE_NAME="employees.csv"
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME,"w",newline="") as f:
        writer=csv.writer(f)
        writer.writerow(["ID","Name","Age","Department","Salary"])

#Add employee
def add_employee():
    emp_id=input("Enter employee id:")
    with open(FILE_NAME,"r") as f:
        reader=csv.reader(f)
        next(reader)
        for row in reader:
            if row[0]==emp_id:
                print("Employee ID already Exists!")
                return
        name=input("Enter employee name:")
        age=input("Enter employee Age:")
        dept=input("Enter employee Department:")
        salary=input("Enter employee salary:")
    with open(FILE_NAME,"a",newline="") as f:
        writer=csv.writer(f)
        writer.writerow([emp_id,name,age,dept,salary])
        print("Employee Added Succussfully")

#view all employees
def view_all():
    with open(FILE_NAME,"r") as f:
        reader=list(csv.reader(f))
        if len(reader)<=1:
            print("No employees Found")
            return
        for row in reader:
            print(row)

#View employee by id
def view_by_id():
    emp_id=input("Enter employee id:")
    with open(FILE_NAME,"r") as f:
        reader=csv.reader(f)
        next(reader)
        for row in reader:
            if row[0]==emp_id:
                print("Employee Found:")
                print("Employee Id:",row[0])
                print("Employee Name:",row[1])
                print("Employee Age:",row[2])
                print("Employee Salary:",row[3])
                return 
        print("Employee not found")

#Update Employee by id
def update_employee():
    emp_id=input("Enter employee id:")
    rows=[]
    found=False
    with open(FILE_NAME,"r") as f:
        reader=csv.reader(f)
        for row in reader:
            if row[0]==emp_id:
                 name=input("Enter employee name:")
                 age=input("Enter employee Age:")
                 dept=input("Enter employee Department:")
                 salary=input("Enter employee salary:")
                 rows.append([emp_id,name,age,dept,salary])
                 found=True
            else:
                rows.append(row)
    if found:
        with open(FILE_NAME,"w",newline="") as f:
            writer=csv.writer(f)
            writer.writerows(rows)
        print("Updated Succuessffully")
    else:
        print("Employee not found")

#Delete employee by id
def delete_employee():
    emp_id=input("Enter employee id:")
    rows=[]
    found=False
    with open(FILE_NAME,"r") as f:
        reader=csv.reader(f)
        for row in reader:
            if row[0]==emp_id:
                 found=True
            else:
                rows.append(row)
    if found:
        with open(FILE_NAME,"w",newline="") as f:
            writer=csv.writer(f)
            writer.writerows(rows)
        print("Employee Deleted Succuessffully")
    else:
        print("Employee not found")

while True:
    print("\n============Employee Management Syste=================")
    print("1.Add New Employee")
    print("2.View All employees")
    print("3.View Employee By Id:")
    print("4.Update Employee By Id")
    print("5.Delete Employee By Id")
    print("6.Exit")
    choice=input("Enter Option:")
    if choice=="1":
        add_employee()
    elif choice=="2":
        view_all()
    elif choice=="3":
        view_by_id()
    elif choice=="4":
        update_employee()
    elif choice=="5":
        delete_employee()
    elif choice=="6":
        break
    else:
        print("Invalid Choice")
        
            

