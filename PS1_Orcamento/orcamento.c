/*
 * PS1 - Orçamento Pessoal
 * CS50x - Harvard University
 * Autor: Maria Sambé
 * 
 * Programa que regista entradas e saídas financeiras,
 * calcula o saldo final e alerta sobre saldo negativo.
 */

#include <stdio.h>

int main(void)
{
    float entrada, saldo = 0;
    int n, i;
    
    printf("=== Orçamento Pessoal ===\n\n");
    printf("Quantos movimentos quer registar? ");
    scanf("%d", &n);
    
    for (i = 0; i < n; i++)
    {
        printf("Movimento %d - Valor (+entrada/-saída): ", i + 1);
        scanf("%f", &entrada);
        saldo += entrada;
    }
    
    printf("\n=== Resultado ===\n");
    printf("Saldo final: %.2f€\n", saldo);
    
    if (saldo < 0)
    {
        printf("⚠️  Atenção: saldo negativo!\n");
    }
    else
    {
        printf("✅ Boa gestão financeira.\n");
    }
    
    return 0;
}
