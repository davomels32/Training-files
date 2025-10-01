students= {}

while True:
     print("Welcome to our Students Record Program.")
     print("1. Add New Student Record")
     print("2. View All Students")
     print("3. Search Student")
     print("4 Delete")
     print ("5 Exit")
     user = input("Please select a menu from the listed menu above 1 to 3: ")

     if user == "1":
         name = input("Enter Student Name: ")
         lastname = input("Enter Student Name: ")
         if name and lastname in students:
             print("Name already Exist")
         else:
             age = input("Enter your age: ")
             clas = input("Enter your class: ")

             sub1 = input("Enter details for subject 1: ")
             score1 = input(f"Enter {sub1} score: ")
             sub2 = input("Enter details for subject 2: ")
             score2 = input(f"Enter {sub2} score: ")
             sub3 = input("Enter details for subject 3: ")
             score3 = input(f"Enter {sub3} score: ")
             sub4 = input("Enter details for subject 4: ")
             score4 = input(f"Enter {sub4} score: ")

             scores = {sub1: score1, sub2: score2, sub3: score3, sub4: score4}

             students[name]= {
                 "Age":age,
                 "Class": clas,
                 "Score":scores
             }
             print(f"Student {name} has registered")


     elif user == "2":
         if not students:
             print("No student in record")
         else:
             print("All Students Record")
             print(students)

     elif user == "3":
         search = input("Enter a name you would like to search for: ").strip()
         if search in students:
             print(f" I have seen the name {search} this is it , {students[search]}")
         else:
             print(f"This name, {search}, is not found.")