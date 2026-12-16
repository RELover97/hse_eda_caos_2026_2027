.intel_syntax noprefix
.text
# Тестовый перехват: у variadic libc на входе rsp % 16 == 8, al == 0.
# r10 caller-saved; аргументы и адрес возврата сохраняются при tail-jmp.
.global __wrap_scanf
__wrap_scanf:
    mov r10, rsp
    and r10, 15
    cmp r10, 8
    jne .Lbad
    test al, al
    jnz .Lbad
    jmp __real_scanf

.global __wrap_printf
__wrap_printf:
    mov r10, rsp
    and r10, 15
    cmp r10, 8
    jne .Lbad
    test al, al
    jnz .Lbad
    jmp __real_printf
.Lbad:
    ud2
