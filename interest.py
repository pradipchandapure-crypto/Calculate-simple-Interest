# A simple program to find simple Interesrt

print("___Simple Interest Calculater___")

# Taking inputs from user
principle = float(input("Enter the principle amount (P) : " ))
rate = float(input("Enter the rate of interest (R) : " ))
time = float(input("Enter the time in years (T)    : " ))

# Calculating simple interest
simple_interest = principle * rate * time / 100

# Calculating total amount
amount = simple_interest + principle

print("\n______Calculation Result______")
print(f"Principal Amount : ₹{principle:.2f}")
print(f"Rate of Interest : {rate:.2f}%")
print(f"Time             : {time:.2f} Years")
print(f"Simple Interest  : ₹{simple_interest:.2f} ")
print(f"Total Amount     : ₹{amount:.2f} ")