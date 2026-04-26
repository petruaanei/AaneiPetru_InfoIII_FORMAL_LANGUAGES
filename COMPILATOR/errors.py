class MiniLangError(Exception):
    pass


class LexerError(MiniLangError):
    pass


class ParserError(MiniLangError):
    pass


class SemanticError(MiniLangError):
    pass


class RuntimeMiniLangError(MiniLangError):
    pass