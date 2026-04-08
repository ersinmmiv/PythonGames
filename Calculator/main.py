print("Welcome to my first Python Calculator!\n")
operatorList = ["+", "-", "*", "/"]
print ("Operators: " + " | ".join(operatorList) + "\n")
firstNum = 0
secondNum = 0
operator = ""

isFirstSet = False
isOperatorSet = False
isSecondSet = False
eqautionSolved = False

while not eqautionSolved:
    while not isFirstSet:
        firstNum = input("Enter the first number: ")
        if firstNum.isdigit():
            firstNum = int(firstNum)
            isFirstSet = True
            break
        else:
            print("Enter a valid number.\n")
            isFirstSet = False
   
   
    if isFirstSet == True:
        while not isOperatorSet:
            operatorInput = input("Enter the operator: ")
            if operatorInput in operatorList:
                operator = operatorInput
                isOperatorSet = True
            else :
                print("Enter a valid operator.\n")
                isOperatorSet = False
                
    if isFirstSet == True and isOperatorSet == True:
        while not isSecondSet:
            secondNum = input("Enter the second number: ")
            if secondNum.isdigit():
                if secondNum == "0" and operator == "/":
                    print("Error: Division by zero is not allowed. Please enter a different number.\n")
                    isSecondSet = False
                    break;
                secondNum = int(secondNum)
                isSecondSet = True
                break;
            else:
                print("Enter a valid number.\n")
                isSecondSet = False
                
                
    
    def Calculate(firstNum, operator, secondNum):    
        if operator == "+":
            return calcAdd(firstNum, secondNum)
        elif operator == "-":
            return calcSub(firstNum, secondNum)
        elif operator == "*":
            return calcMul(firstNum, secondNum)
        elif operator == "/":
            return calcDiv(firstNum, secondNum)
    
                
    # Calculator Methods
    def calcAdd(num1, num2):
        return num1 + num2
    
    def calcSub(num1, num2):
        return num1 - num2
    
    def calcMul(num1, num2):
        return num1 * num2
    
    def calcDiv(num1, num2):
        if num2 == 0:
            print("Error: Division by zero is not allowed.")
            return "N/A"
        else:
            return num1 / num2
    
    if isSecondSet: 
        print("Enter '=' to calculate the result or enter a new operator to continue the equation.")
        finalInput = input("Enter your choice: ")
        if finalInput == "=":
            print("Result: " + str(Calculate(firstNum, operator, secondNum)))
            isFirstSet = False
            isOperatorSet = False
            isSecondSet = False
            eqautionSolved = True
        elif finalInput in operatorList:
            firstNum = Calculate(firstNum, operator, secondNum)
            operator = finalInput
            isOperatorSet = True
            isSecondSet = False
    
        