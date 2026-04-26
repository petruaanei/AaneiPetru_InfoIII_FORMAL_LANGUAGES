from ast_nodes import *

class IRGenerator:
    def __init__(self):
        self.code = []
        self.temp_count = 0
        self.label_count = 0

    def new_temp(self):
        self.temp_count += 1
        return f"t{self.temp_count}"

    def new_label(self):
        self.label_count += 1
        return f"L{self.label_count}"

    def generate(self, statements):
        for stmt in statements:
            self.gen_stmt(stmt)
        return self.code

    def gen_stmt(self, stmt):
        if isinstance(stmt, VarDecl):
            self.code.append(f"DECL {stmt.type} {stmt.name}")

            if stmt.expr:
                value = self.gen_expr(stmt.expr)
                self.code.append(f"{stmt.name} = {value}")

        elif isinstance(stmt, Assign):
            value = self.gen_expr(stmt.expr)
            self.code.append(f"{stmt.name} = {value}")

        elif isinstance(stmt, Print):
            value = self.gen_expr(stmt.expr)
            self.code.append(f"PRINT {value}")

        elif isinstance(stmt, If):
            condition = self.gen_expr(stmt.condition)
            end_label = self.new_label()

            self.code.append(f"IF_FALSE {condition} GOTO {end_label}")

            for s in stmt.body:
                self.gen_stmt(s)

            self.code.append(f"LABEL {end_label}")

        elif isinstance(stmt, While):
            start_label = self.new_label()
            end_label = self.new_label()

            self.code.append(f"LABEL {start_label}")

            condition = self.gen_expr(stmt.condition)
            self.code.append(f"IF_FALSE {condition} GOTO {end_label}")

            for s in stmt.body:
                self.gen_stmt(s)

            self.code.append(f"GOTO {start_label}")
            self.code.append(f"LABEL {end_label}")

    def gen_expr(self, expr):
        if isinstance(expr, Number):
            return str(expr.value)

        if isinstance(expr, Bool):
            return "1" if expr.value else "0"

        if isinstance(expr, Var):
            return expr.name

        if isinstance(expr, UnaryOp):
            value = self.gen_expr(expr.expr)
            temp = self.new_temp()
            self.code.append(f"{temp} = {expr.op}{value}")
            return temp

        if isinstance(expr, BinOp):
            left = self.gen_expr(expr.left)
            right = self.gen_expr(expr.right)

            temp = self.new_temp()
            self.code.append(f"{temp} = {left} {expr.op} {right}")

            return temp