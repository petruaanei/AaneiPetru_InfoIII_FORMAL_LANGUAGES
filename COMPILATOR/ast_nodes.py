class Number:
    def __init__(self, value):
        self.value = value

class Bool:
    def __init__(self, value):
        self.value = value == "true"

class Var:
    def __init__(self, name):
        self.name = name

class BinOp:
    def __init__(self, left, op, right):
        self.left = left
        self.op = op
        self.right = right

class UnaryOp:
    def __init__(self, op, expr):
        self.op = op
        self.expr = expr

class VarDecl:
    def __init__(self, type_, name, expr=None):
        self.type = type_
        self.name = name
        self.expr = expr

class Assign:
    def __init__(self, name, expr):
        self.name = name
        self.expr = expr

class Print:
    def __init__(self, expr):
        self.expr = expr

class If:
    def __init__(self, condition, body):
        self.condition = condition
        self.body = body

class While:
    def __init__(self, condition, body):
        self.condition = condition
        self.body = body