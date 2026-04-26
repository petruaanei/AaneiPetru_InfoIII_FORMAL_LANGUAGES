import sys

from lexer import tokenize
from parser_minilang import Parser
from semantic import SemanticAnalyzer
from ir_generator import IRGenerator
from optimizer import Optimizer
from assembly_generator import AssemblyGenerator
from interpreter import Interpreter
from errors import MiniLangError

def compile_code(code):
    tokens = tokenize(code)

    parser = Parser(tokens)
    ast = parser.parse()

    semantic = SemanticAnalyzer()
    semantic.analyze(ast)

    ir_generator = IRGenerator()
    ir = ir_generator.generate(ast)

    optimizer = Optimizer()
    optimized_ir = optimizer.optimize(ir)

    asm_generator = AssemblyGenerator()
    asm = asm_generator.generate(optimized_ir)

    interpreter = Interpreter()
    program_output = interpreter.run(ast)

    save_output(code, tokens, optimized_ir, asm, program_output)

def save_output(code, tokens, optimized_ir, asm, program_output):
    with open("output.asm", "w", encoding="utf-8") as f:
        f.write("COD SURSA\n")
        for line in code.splitlines():
            f.write("; " + line + "\n")

        f.write("\n; TOKENS\n")
        for token in tokens:
            f.write("; " + str(token) + "\n")

        f.write("\nANALIZA SINTACTICA/AST\n")
        f.write("AST construit cu succes.\n\n")

        f.write("\nANALIZA SEMANTICA\n")
        f.write("Nu exista erori semantice.\n\n")

        f.write("\nCOD INTERMEDIAR IR OPTIMIZAT\n\n")
        for line in optimized_ir:
            f.write("; " + line + "\n")

        f.write("\nPSEUDO ASSEMBLY x86-64\n\n")
        for line in asm:
            f.write(line + "\n")

        f.write("\nOUTPUT PROGRAM\n\n")
        if program_output:
            for line in program_output:
                f.write("; " + line + "\n")
        else:
            f.write("Programul nu a afisat nimic\n")

    with open("program_output.txt", "w", encoding="utf-8") as f:
        if program_output:
            for line in program_output:
                f.write(line + "\n")
        else:
            f.write("Programul nu a afisat nimic\n")


def main():
    if len(sys.argv) < 2:
        sys.exit(1)

    file_name = sys.argv[1]

    try:
        with open(file_name, "r", encoding="utf-8") as f:
            source_code = f.read()
        compile_code(source_code)
        print("Codul generat este in output.asm")
        print("Rezultatul programului este in program_output.txt")

    except FileNotFoundError:
        print(f"Eroare:fisierul '{file_name}' nu exista")

    except MiniLangError as error:
        print(f"Eroare MiniLang:{error}")

    except Exception as error:
        print(f"Eroare neasteptata:{error}")

if __name__ == "__main__":
    main()