from ast_nodes import *
from errors import RuntimeMiniLangError

class Interpreter:
    def __init__(self):
        self.variables = {}
        self.output = []

    def run(self, statements):
        for stmt in statements:
            self.execute(stmt)
        return self.output

    def execute(self, stmt):
        if isinstance(stmt, VarDecl):
            if stmt.expr is None:
                if stmt.type == "int":
                    value = 0
                elif stmt.type == "float":
                    value = 0.0
                elif stmt.type == "bool":
                    value = False
                else:
                    raise RuntimeMiniLangError("Tip necunoscut")
            else:
                value = self.eval_expr(stmt.expr)
            self.variables[stmt.name] = value
        elif isinstance(stmt, Assign):
            if stmt.name not in self.variables:
                raise RuntimeMiniLangError(f"Variabila '{stmt.name}' nu exista")

            self.variables[stmt.name] = self.eval_expr(stmt.expr)
        elif isinstance(stmt, Print):
            value = self.eval_expr(stmt.expr)
            self.output.append(str(value))
        elif isinstance(stmt, If):
            condition = self.eval_expr(stmt.condition)
            if condition:
                for s in stmt.body:
                    self.execute(s)
        elif isinstance(stmt, While):
            while self.eval_expr(stmt.condition):
                for s in stmt.body:
                    self.execute(s)
    def eval_expr(self, expr):
        if isinstance(expr, Number):
            return expr.value
        if isinstance(expr, Bool):
            return expr.value
        if isinstance(expr, Var):
            if expr.name not in self.variables:
                raise RuntimeMiniLangError(f"Variabila '{expr.name}' nu exista")
            return self.variables[expr.name]
        if isinstance(expr, UnaryOp):
            value = self.eval_expr(expr.expr)
            if expr.op == "-":
                return -value
            if expr.op == "!":
                return not value
        if isinstance(expr, BinOp):
            left = self.eval_expr(expr.left)
            right = self.eval_expr(expr.right)
            if expr.op == "+":
                return left + right
            if expr.op == "-":
                return left - right
            if expr.op == "*":
                return left * right
            if expr.op == "/":
                if right == 0:
                    raise RuntimeMiniLangError("Impartire la zero la runtime")
                return left / right
            if expr.op == "%":
                if right == 0:
                    raise RuntimeMiniLangError("Modulo la zero la runtime")
                return left % right
            if expr.op == "<":
                return left < right
            if expr.op == ">":
                return left > right
            if expr.op == "<=":
                return left <= right
            if expr.op == ">=":
                return left >= right
            if expr.op == "==":
                return left == right
            if expr.op == "!=":
                return left != right
            if expr.op == "&&":
                return left and right
            if expr.op == "||":
                return left or right
        raise RuntimeMiniLangError("Expresie runtime invalida")