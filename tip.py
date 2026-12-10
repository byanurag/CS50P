cost = float(input("How much was the meal? "))
tip = float(input("What percentage would you like to top? "))

answer = round(((cost/100)*tip), 2)

print(f"Leave ${answer}")
