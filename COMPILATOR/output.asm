COD SURSA
; int a = 5;
; int b = 4;
; int c;
; 
; c = a * b * a + 2;
; 
; print(c);

; TOKENS
; TYPE(int)
; ID(a)
; OP(=)
; INT(5)
; SEMI(;)
; TYPE(int)
; ID(b)
; OP(=)
; INT(4)
; SEMI(;)
; TYPE(int)
; ID(c)
; SEMI(;)
; ID(c)
; OP(=)
; ID(a)
; OP(*)
; ID(b)
; OP(*)
; ID(a)
; OP(+)
; INT(2)
; SEMI(;)
; PRINT(print)
; LPAREN(()
; ID(c)
; RPAREN())
; SEMI(;)
; EOF(EOF)

ANALIZA SINTACTICA/AST
AST construit cu succes.


ANALIZA SEMANTICA
Nu exista erori semantice.


COD INTERMEDIAR IR OPTIMIZAT

; DECL int a
; a = 5
; DECL int b
; b = 4
; DECL int c
; t1 = a * b
; t2 = t1 * a
; t3 = t2 + 2
; c = t3
; PRINT c

PSEUDO ASSEMBLY x86-64

section .text
global _start
_start:
    ; DECL int a
    ; a = 5
    ; DECL int b
    ; b = 4
    ; DECL int c
    ; t1 = a * b
    ; t2 = t1 * a
    ; t3 = t2 + 2
    ; c = t3
    ; print c
    mov rax, 60
    xor rdi, rdi
    syscall

OUTPUT PROGRAM

; 102
