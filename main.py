
class human:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        #print(f"Name: {name}, Age: {age}")
    #print("Human class initialized")

class main:
    def __init__(self):
        print("Hello world")
        a = 5
        print(a)
        example = human("Ali",18)
        print (f"Example name is: {example.name}, Example age is: {example.age}")
m = main()