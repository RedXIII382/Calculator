class Calculator:
    '''Creates a simple model of a calculator.'''
    def __init__(self):
        '''Initialize default values.'''
        self.num1 = None
        self.num2 = None

    def addition(self, num1, num2):
        '''Adds two user inputted numbers.'''
        try:
            sum = int(num1) + int(num2)
        except ValueError:
            print('Please input valid number.')
        else:
            print(sum)


    def subtraction(self, num1, num2):
        '''Subtracts two user inputted numbers.'''
        try:
            value = int(num1) - int(num2)
        except ValueError:
            print('Please input valid number.')
        else:
            print(value)


    def multiplication(self, num1, num2):
        '''Multiplies two user inputted numbers.'''
        try:
            value = int(num1) * int(num2)
        except ValueError:
            print('Please input valid number.')
        else:
            print(value)


    def division(self, num1, num2):
        '''Divides two user inputted numbers.'''
        try:
            value = int(num1) / int(num2)
        except ValueError:
            print('Please input valid number.')
        except ZeroDivisionError:
            print("You can't divide by zero, please use another number.")
        else:
            print(value)

            
while True:
    cal = Calculator()
    action = input("What operation do you want to do? (Add/Subtract/Multiply/Divide) ")
    if action.lower() == 'add':
        num1 = input('Enter first number: ')
        if num1 == 'q':
            break
        num2 = input('Enter second number: ')
        if num2 == 'q':
            break
        cal.addition(num1, num2)
    elif action.lower() == 'subtract':
        num1 = input('Enter first number: ')
        if num1 == 'q':
            break
        num2 = input('Enter second number: ')
        if num2 == 'q':
            break
        cal.subtraction(num1, num2)    
    elif action.lower() == 'multiply':
        num1 = input('Enter first number: ')
        if num1 == 'q':
            break
        num2 = input('Enter second number: ')
        if num2 == 'q':
            break
        cal.multiplication(num1, num2)
    elif action.lower() == 'divide':
        num1 = input('Enter first number: ')
        if num1 == 'q':
            break
        num2 = input('Enter second number: ')
        if num2 == 'q':
            break
        cal.division(num1, num2)
    elif action.lower() == 'q':
        break
    else:
        print('Please choose a valid operation.')
        
            


#calculator = Calculator()
#calculator.addition(4, 2)
#calculator.subtraction(4, 2)
#calculator.multiplication(4, 3)
#calculator.division(4, 9)