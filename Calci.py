from Opeartion import operations

choice="n"

while choice=="n":
    print("\n" * 20)
    print("Welcome to the calculator")
    number_1=int(input("Enter the first number: "))
    print("+\n-\n*\n/")
    op=input("Enter the operation: ")
    number_2=int(input("Enter the second number: "))
    result=operations[op](number_1,number_2)
    print(f"The result is: {result}")
    choice=input("Do you want to continue with the result? (y/n): ")
    while choice=="y":
        number_1=result
        print("+\n-\n*\n/")
        op=input("Enter the operation: ")
        number_2=int(input("Enter the second number: "))
        result=operations[op](number_1,number_2)
        print(f"The result is: {result}")
        choice=input("Do you want to continue with the result? (y/n): ")
    
        
