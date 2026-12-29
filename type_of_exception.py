# different types of exception
#Zero division error
# value error
# type error
# key error
# file not found error
# name error
# import error
# attribute error
#  

# Multiple exception handling
#


    #question 1
    # Bank Withdrawal system

    # Create a banking application 
    # requirement
    # intitial balance = 1000
    # accept withdrawal amount
    # Handle invalid input
    # raise exception if withdrawal amount exceeds the balance
    # rAISE exception if withdrawal amount IS ZERO or negative
    # Display the remaning balance

# Bank Withdrawal System


from turtle import st


balance = 10000

print("Welcome to the Banking System")
print("Your current balance is:", balance)

try:
    amount = float(input("Enter withdrawal amount: "))
    if amount <= 0:
        raise ValueError("Withdrawal amount must be greater than zero")
    
    if amount > balance:
        raise Exception("Insufficient balance")
    balance = balance - amount

    print("Withdrawal Successful!")
    print("Remaining Balance :", balance)

except ValueError as e:
    print("Invalid Input:", e)

except Exception as e:
    print("Error:", e)

finally:
    print("Remaining balance:", balance)