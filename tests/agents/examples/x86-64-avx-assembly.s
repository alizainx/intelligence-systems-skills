    .text
    .globl main
main:
    pushq %rbp
    movq %rsp, %rbp
    movl $40, %eax
    addl $2, %eax
    cmpl $42, %eax
    jne 1f
    xorl %eax, %eax
    popq %rbp
    ret
1:  movl $1, %eax
    popq %rbp
    ret
    .section .note.GNU-stack,"",@progbits
