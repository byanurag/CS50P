camel = input("CamelCase: ")
snake = ""

for _ in camel:
    if _.isupper():
       snake += "_" + _.lower()
    else:
        snake += _

print(snake)
    