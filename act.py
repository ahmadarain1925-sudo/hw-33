def check_age():
    while True:
        # 1. Take Input and Validate (check if it's a valid integer)
        age_input = input("Please enter your age: ")
        
        try:
            age = int(age_input)
            
            # 2. Check if the age is reasonable (e.g., between 0 and 120)
            if 0 < age <= 120:
                print(f"Valid age entered: {age}")
                
                # 3. Check if age is even or odd
                if age % 2 == 0:
                    print(f"{age} is an Even age.")
                else:
                    print(f"{age} is an Odd age.")
                break # Exit loop after valid input
            else:
                print("Error: Age must be a realistic positive number (1-120).")
        except ValueError:
            # Handles non-numeric input (e.g., 'abc')
            print("Error: Invalid input. Please enter a numerical value.")

# Run the function
check_age()
