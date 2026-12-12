val = input("What is the answer to the Great Question of Life, the Universe, and Everything? ")
val = val.strip().lower()

match val:
    case "42" | "forty two" | "forty-two":
        print("Yes")
    case _:
        print("No")