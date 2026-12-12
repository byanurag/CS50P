x, y, z = input("Expression: ").split()
x, z = float(x), float(z)

match y:
    case "+":
        result = x + z
    case "-":
        result = x - z
    case "*":
        result = x * z
    case "/":
        result = x / z

print(f"{result:.1f}")