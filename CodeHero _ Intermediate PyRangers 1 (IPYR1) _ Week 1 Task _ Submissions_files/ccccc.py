fruits = ["apples", "banana", "pineapple"]
print(fruits[1])
fruits.append("Tangerine")
print(fruits)
fruits.insert(1, "Coconut")
print(fruits)
num = [2, 67,4,56,90,23,1, -45]
print(sorted(num))
print(len(num))
print(len(fruits))
print(sum(num))
print(max(num))
print (min(num))
print(fruits.pop(2))

person = ("David", 23, "Green")
print(person[1])


personal_details = {"Name": "David", "Age": 34, "Height": 6, "Favourite color": "Blue"}
d = personal_details["Name"]
print(f"The person's name is {d}")
personal_details["Name"] = "Brian"
print(f"The person's name has changed to {personal_details["Name"]}")
del personal_details["Favourite color"]
print(personal_details)


