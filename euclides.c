#include <stdio.h>
#include <stdlib.h>
#include <time.h>

// Algoritmo recursivo de Euclides
int gcd_recursive(int a, int b) {
    if (b == 0)
        return a;
    return gcd_recursive(b, a % b);
}

// Versión iterativa para comparar
int gcd_iterative(int a, int b) {
    while (b != 0) {
        int temp = b;
        b = a % b;
        a = temp;
    }
    return a;
}

double measure_time(int (*func)(int, int), int a, int b, int iterations) {
    clock_t start, end;
    
    start = clock();
    for (int i = 0; i < iterations; i++) {
        func(a, b);
    }
    end = clock();
    
    return ((double)(end - start)) / CLOCKS_PER_SEC;
}

int main() {
    int test_cases[][2] = {
        {48, 18},
        {1071, 462},
        {123456, 7890},
        {1000000, 100},
        {987654321, 123456789}
    };
    
    int iterations = 1000000;
    int num_tests = sizeof(test_cases) / sizeof(test_cases[0]);
    
    printf("=== ALGORITMO DE EUCLIDES - C ===\n");
    printf("Iteraciones por prueba: %d\n\n", iterations);
    
    for (int i = 0; i < num_tests; i++) {
        int a = test_cases[i][0];
        int b = test_cases[i][1];
        
        double time_recursive = measure_time(gcd_recursive, a, b, iterations);
        double time_iterative = measure_time(gcd_iterative, a, b, iterations);
        
        printf("Caso %d: gcd(%d, %d) = %d\n", i+1, a, b, gcd_recursive(a, b));
        printf("  Recursivo: %.4f segundos\n", time_recursive);
        printf("  Iterativo: %.4f segundos\n", time_iterative);
        printf("  Diferencia: %.2f%%\n\n", 
               (time_iterative - time_recursive) / time_recursive * 100);
    }
    
    return 0;
}