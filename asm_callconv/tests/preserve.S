.intel_syntax noprefix
.text
# Обёртки для тестов, не часть семинарских решений.
# Проверяем все callee-saved регистры и значение rsp после возврата.
# Для calculate также копируем 7-й и 8-й аргументы в исходящую область стека.
.macro enter_check
    push rbp
    mov rbp, rsp
    push rbx
    push r12
    push r13
    push r14
    push r15
    sub rsp, 24
    mov qword ptr [rsp + 16], rsp
    mov rbx, -1
    mov r12, -1
    mov r13, -1
    mov r14, -1
    mov r15, -1
.endm
.macro exit_check
    cmp rsp, qword ptr [rsp + 16]
    jne .Lbad
    cmp rbp, -1
    jne .Lbad
    cmp rbx, -1
    jne .Lbad
    cmp r12, -1
    jne .Lbad
    cmp r13, -1
    jne .Lbad
    cmp r14, -1
    jne .Lbad
    cmp r15, -1
    jne .Lbad
    add rsp, 24
    pop r15
    pop r14
    pop r13
    pop r12
    pop rbx
    pop rbp
    ret
.endm
#ifdef TEST_CALCULATE
.global __wrap_calculate
__wrap_calculate:
    enter_check
    mov r10, [rbp + 16]
    mov [rsp], r10
    mov r10, [rbp + 24]
    mov [rsp + 8], r10
    mov rbp, -1
    call __real_calculate
    exit_check
#else
.global __wrap_process
__wrap_process:
    enter_check
    mov rbp, -1
    call __real_process
    exit_check
#endif
.Lbad:
    ud2
