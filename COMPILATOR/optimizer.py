import re


class Optimizer:
    def optimize(self, code):
        optimized = []

        for line in code:
            optimized.append(self.constant_fold(line))

        return optimized

    def constant_fold(self, line):
        pattern = r"(t\d+) = (-?\d+(?:\.\d+)?) ([+\-*/%]) (-?\d+(?:\.\d+)?)$"
        match = re.match(pattern, line)

        if not match:
            return line

        temp, a, op, b = match.groups()

        a = float(a) if "." in a else int(a)
        b = float(b) if "." in b else int(b)

        if op == "+":
            result = a + b
        elif op == "-":
            result = a - b
        elif op == "*":
            result = a * b
        elif op == "/":
            if b == 0:
                return line
            result = a / b
        elif op == "%":
            if b == 0:
                return line
            result = a % b
        else:
            return line

        if isinstance(result, float) and result.is_integer():
            result = int(result)

        return f"{temp} = {result}"