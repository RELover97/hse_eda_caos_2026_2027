.intel_syntax noprefix
.text
.global calculate

# int64_t calculate(int64_t a, int64_t b, int64_t c, int64_t d,
#                   int64_t e, int64_t f, int64_t x, int64_t y);
# Возвращает x * (y + 1) + (a + b + c + d + e + f).
# Все промежуточные значения представимы в int64_t.
# ABI: a..f = rdi,rsi,rdx,rcx,r8,r9; x,y = в стеке; результат = rax.
calculate:
    # Пролог. Сохраняем rbp вызывающей функции и фиксируем базу кадра.
    push rbp
    mov rbp, rsp

    # Первый аргумент на стеке находится после старого rbp и адреса возврата.
    # r10 и r11 — временные caller-saved регистры: сохранять их не требуется.
    mov r10, qword ptr [rbp + 16]   # x
    mov r11, qword ptr [rbp + 24]   # y
    add r11, 1                     # y + 1
    imul r10, r11                  # x * (y + 1)

    # Все шесть аргументов ещё в исходных регистрах. Сумма накапливается в rax.
    mov rax, rdi
    add rax, rsi
    add rax, rdx
    add rax, rcx
    add rax, r8
    add rax, r9

    # Результат в rax, как требует ABI. Переполнение исключено условием.
    add rax, r10

    # Эпилог. Восстанавливаем стек и rbp; ret заберёт адрес возврата.
    mov rsp, rbp
    pop rbp
    ret
