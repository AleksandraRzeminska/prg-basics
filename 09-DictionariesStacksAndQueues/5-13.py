def f(rownanie):
    stack=[]

    rozdział = rownanie.split()
    for token in rozdział:
        if token == "=":
            return stack.pop() if stack else None

        elif token in ("+", "-", "*", "/"):
            b = stack.pop()
            a = stack.pop()

            if token == "+":
                stack.append(a + b)
            elif token == "-":
                stack.append(a - b)
            elif token == "*":
                stack.append(a * b)
            elif token == "/":
                stack.append(a / b)

        else:
            stack.append(float(token))

    # Jeśli na końcu wyrażenia nie było znaku '=', i tak zwracamy wynik ze szczytu stosu
    return stack.pop() if stack else None