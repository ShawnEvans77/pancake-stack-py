def execute(program):
    stack = []

    for line in program:
        match line:
            case "Put this X pancake on top!":
                stack.append("X")


with open("program.txt", "r") as file:
    program = file.read()
    print(program)