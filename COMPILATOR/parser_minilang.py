from ast_nodes import *
from errors import ParserError


class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def current(self):
        return self.tokens[self.pos]

    def eat(self, type_, value=None):
        token = self.current()

        if token.type != type_:
            raise ParserError(f"Asteptam {type_}, dar am primit {token}")

        if value is not None and token.value != value:
            raise ParserError(f"Asteptam {value}, dar am primit {token.value}")

        self.pos += 1
        return token

    def parse(self):
        statements = []

        while self.current().type != "EOF":
            statements.append(self.statement())

        return statements

    def statement(self):
        token = self.current()

        if token.type == "TYPE":
            return self.var_decl()

        if token.type == "ID":
            return self.assignment()

        if token.type == "PRINT":
            return self.print_stmt()

        if token.type == "IF":
            return self.if_stmt()

        if token.type == "WHILE":
            return self.while_stmt()

        raise ParserError(f"Instructiune invalida: {token}")

    def var_decl(self):
        type_ = self.eat("TYPE").value
        name = self.eat("ID").value

        expr = None
        if self.current().type == "OP" and self.current().value == "=":
            self.eat("OP", "=")
            expr = self.expression()

        self.eat("SEMI")
        return VarDecl(type_, name, expr)

    def assignment(self):
        name = self.eat("ID").value
        self.eat("OP", "=")
        expr = self.expression()
        self.eat("SEMI")
        return Assign(name, expr)

    def print_stmt(self):
        self.eat("PRINT")
        self.eat("LPAREN")
        expr = self.expression()
        self.eat("RPAREN")
        self.eat("SEMI")
        return Print(expr)

    def if_stmt(self):
        self.eat("IF")
        self.eat("LPAREN")
        condition = self.expression()
        self.eat("RPAREN")
        self.eat("LBRACE")

        body = []
        while self.current().type != "RBRACE":
            body.append(self.statement())

        self.eat("RBRACE")
        return If(condition, body)

    def while_stmt(self):
        self.eat("WHILE")
        self.eat("LPAREN")
        condition = self.expression()
        self.eat("RPAREN")
        self.eat("LBRACE")

        body = []
        while self.current().type != "RBRACE":
            body.append(self.statement())

        self.eat("RBRACE")
        return While(condition, body)

    def expression(self):
        return self.logical_or()

    def logical_or(self):
        node = self.logical_and()

        while self.current().type == "OP" and self.current().value == "||":
            op = self.eat("OP").value
            node = BinOp(node, op, self.logical_and())

        return node

    def logical_and(self):
        node = self.equality()

        while self.current().type == "OP" and self.current().value == "&&":
            op = self.eat("OP").value
            node = BinOp(node, op, self.equality())

        return node

    def equality(self):
        node = self.comparison()

        while self.current().type == "OP" and self.current().value in ("==", "!="):
            op = self.eat("OP").value
            node = BinOp(node, op, self.comparison())

        return node

    def comparison(self):
        node = self.term()

        while self.current().type == "OP" and self.current().value in ("<", ">", "<=", ">="):
            op = self.eat("OP").value
            node = BinOp(node, op, self.term())

        return node

    def term(self):
        node = self.factor()

        while self.current().type == "OP" and self.current().value in ("+", "-"):
            op = self.eat("OP").value
            node = BinOp(node, op, self.factor())

        return node

    def factor(self):
        node = self.unary()

        while self.current().type == "OP" and self.current().value in ("*", "/", "%"):
            op = self.eat("OP").value
            node = BinOp(node, op, self.unary())

        return node

    def unary(self):
        if self.current().type == "OP" and self.current().value in ("-", "!"):
            op = self.eat("OP").value
            return UnaryOp(op, self.unary())

        return self.primary()

    def primary(self):
        token = self.current()

        if token.type == "INT":
            return Number(int(self.eat("INT").value))

        if token.type == "FLOAT":
            return Number(float(self.eat("FLOAT").value))

        if token.type == "BOOL":
            return Bool(self.eat("BOOL").value)

        if token.type == "ID":
            return Var(self.eat("ID").value)

        if token.type == "LPAREN":
            self.eat("LPAREN")
            expr = self.expression()
            self.eat("RPAREN")
            return expr

        raise ParserError(f"Expresie invalida: {token}")