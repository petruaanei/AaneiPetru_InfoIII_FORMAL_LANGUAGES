from ast_nodes import *
from errors import SemanticError


class SemanticAnalyzer:
    def __init__(self):
        self.symbols = {}

    def analyze(self, statements):
        for stmt in statements:
            self.check_statement(stmt)

    def check_statement(self, stmt):
        if isinstance(stmt, VarDecl):
            if stmt.name in self.symbols:
                raise SemanticError(f"Variabila '{stmt.name}' este deja declarata")

            self.symbols[stmt.name] = stmt.type

            if stmt.expr:
                expr_type = self.check_expr(stmt.expr)
                if not self.compatible(stmt.type, expr_type):
                    raise SemanticError(f"Tip incompatibil pentru '{stmt.name}'")

        elif isinstance(stmt, Assign):
            if stmt.name not in self.symbols:
                raise SemanticError(f"Variabila '{stmt.name}' nu este declarata")

            expr_type = self.check_expr(stmt.expr)
            var_type = self.symbols[stmt.name]

            if not self.compatible(var_type, expr_type):
                raise SemanticError(f"Nu poti atribui {expr_type} la {var_type}")

        elif isinstance(stmt, Print):
            self.check_expr(stmt.expr)

        elif isinstance(stmt, If):
            if self.check_expr(stmt.condition) != "bool":
                raise SemanticError("Conditia din if trebuie sa fie bool")

            for s in stmt.body:
                self.check_statement(s)

        elif isinstance(stmt, While):
            if self.check_expr(stmt.condition) != "bool":
                raise SemanticError("Conditia din while trebuie sa fie bool")

            for s in stmt.body:
                self.check_statement(s)

    def check_expr(self, expr):
        if isinstance(expr, Number):
            return "float" if isinstance(expr.value, float) else "int"

        if isinstance(expr, Bool):
            return "bool"

        if isinstance(expr, Var):
            if expr.name not in self.symbols:
                raise SemanticError(f"Variabila '{expr.name}' nu este declarata")
            return self.symbols[expr.name]

        if isinstance(expr, UnaryOp):
            expr_type = self.check_expr(expr.expr)

            if expr.op == "-" and expr_type in ("int", "float"):
                return expr_type

            if expr.op == "!" and expr_type == "bool":
                return "bool"

            raise SemanticError(f"Operator unar invalid: {expr.op}")

        if isinstance(expr, BinOp):
            left = self.check_expr(expr.left)
            right = self.check_expr(expr.right)

            if expr.op in ("+", "-", "*", "/", "%"):
                if left in ("int", "float") and right in ("int", "float"):
                    if expr.op in ("/", "%") and isinstance(expr.right, Number) and expr.right.value == 0:
                        raise SemanticError("Impartire la zero detectata")
                    return "float" if "float" in (left, right) else "int"

                raise SemanticError("Operator aritmetic aplicat pe tipuri gresite")

            if expr.op in ("<", ">", "<=", ">="):
                if left in ("int", "float") and right in ("int", "float"):
                    return "bool"
                raise SemanticError("Comparatie invalida")

            if expr.op in ("==", "!="):
                if left == right:
                    return "bool"
                raise SemanticError("Comparatie intre tipuri diferite")

            if expr.op in ("&&", "||"):
                if left == "bool" and right == "bool":
                    return "bool"
                raise SemanticError("Operator logic aplicat pe valori non-bool")

        raise SemanticError("Expresie necunoscuta")

    def compatible(self, var_type, expr_type):
        return var_type == expr_type or (var_type == "float" and expr_type == "int")