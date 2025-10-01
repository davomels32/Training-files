'''f =open("ted.doc", "w")
new_data = input("Enter your details: ")
f.write(new_data)
f.close()'''

file_path = "aisha.txt"
with open(file_path, 'r') as file:
    content = file.read()
    print("File content:", content)

