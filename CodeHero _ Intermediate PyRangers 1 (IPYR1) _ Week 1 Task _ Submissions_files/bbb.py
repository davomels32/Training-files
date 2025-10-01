g = 10
f = "Amber"# This is a global variable
def print_global():
    l = 5  # This is a local variable defined within the function
    print("Global variable:", g)
    print("Local variable:", l)
    print(f)

print_global()
print(g)

print(f)

