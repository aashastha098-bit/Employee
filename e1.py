class Employee:


    #Initializing (Constructor)
    def __init__(self):
        print("Employee made.")

    #Deleting (Destructor)
    def __del__(self):
        print("Destructor called, Employee Terminated.")

obj = Employee()
del obj