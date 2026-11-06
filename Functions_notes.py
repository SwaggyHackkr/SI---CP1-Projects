#SI, Function notes

#Use def to define a function after name it and have parenthesis in the parenthesis we write the parameters of the function and then we write a colon and then we write the code that we want to execute when we call the function.

#A parameter is a variable that we pass to the function when we call it. We can have as many parameters as we want, and we can also have default values for parameters.

#Functions are used to organize code into reusable blocks. They can take input, process it, and return output. Functions help in reducing code duplication and improving readability.

#A Argument is a value that we pass to the function when we call it. It can be a variable, a literal value, or an expression. The number and type of arguments must match the parameters defined in the function.

#Scope is the region of the code where a variable is defined and can be accessed. Variables defined inside a function have local scope, meaning they can only be accessed within that function. Variables defined outside of any function have global scope and can be accessed from anywhere in the code.

#Modularity is the practice of breaking down a program into smaller, manageable, and independent modules or functions. Each module should perform a specific task and can be developed, tested, and maintained independently. This approach enhances code readability, reusability, and maintainability.

#Resuability is the ability to use the same code or function in different parts of a program or in different programs without having to rewrite it. Functions promote reusability by allowing developers to define a block of code once and call it multiple times with different arguments.


name=input("Enter your name: ")

def birthday(name, age):
    print("Happy Birthday to you")
    print("Happy Birthday to you")
    print(f"Happy Birthday dear {name}!")
    print("Happy Birthday to you")

print("November")
birthday("John")
print("December")
birthday("Mary")
print("January")
birthday("Peter")
print("February")