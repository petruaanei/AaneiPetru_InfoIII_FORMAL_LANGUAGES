class AssemblyGenerator:
    def generate(self, ir):
        asm = []

        asm.append("section .text")
        asm.append("global _start")
        asm.append("_start:")

        for line in ir:
            if line.startswith("DECL"):
                asm.append(f"    ; {line}")

            elif line.startswith("PRINT"):
                value = line.split(" ", 1)[1]
                asm.append(f"    ; print {value}")

            elif line.startswith("LABEL"):
                label = line.split()[1]
                asm.append(f"{label}:")

            elif line.startswith("GOTO"):
                label = line.split()[1]
                asm.append(f"    jmp {label}")

            elif line.startswith("IF_FALSE"):
                parts = line.split()
                condition = parts[1]
                label = parts[3]

                asm.append(f"    cmp {condition}, 0")
                asm.append(f"    je {label}")

            elif "=" in line:
                left, right = line.split("=", 1)
                asm.append(f"    ; {left.strip()} = {right.strip()}")

        asm.append("    mov rax, 60")
        asm.append("    xor rdi, rdi")
        asm.append("    syscall")

        return asm