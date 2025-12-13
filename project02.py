while True:
    print("Welcome to the Pattern Generator and Number Analyzer!")
    print("Select an option:")
    print("1. Generate  Pattern")
    print("2. Analyze a Range of Numbers")
    print("3. Exit")
    print()
    num=int(input("Enter your choice: "))
    match num:
        case 1:
            sub=int(input("Enter the number of rows for the pattern:  "))
            
            for i in range(1,sub+1):
                for j in range(i):
                    print("*",end=" ")
                print()  
        case 2:
            num1=int(input("Enter the start of the range: "))
            num2=int(input("Enter the end of the range: "))
            Total=0
            for i in range(num1,num2+1):
                if i%2==0:
                    print("Number",i, "is Even")
                else:
                    print("Number",i, "is Odd")
                Total=Total +i
            print(f"Sum of all numbers from {num1} to {num2} is: ",Total)
        case 3:
            print("Exiting the program. Goodbye!")
            break
        case _:
            print("Invalid choice. Please enter 1,2, or 3")





