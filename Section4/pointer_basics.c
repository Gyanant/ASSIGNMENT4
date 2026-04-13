#include <stdio.h>

int main() {
    int port = 80;          // integer variable
    int *ptr = &port;       // pointer to port

    // Print using variable
    printf("Port value (variable): %d\n", port);

    // Print using pointer
    printf("Port value (pointer): %d\n", *ptr);

    // Change value using pointer
    *ptr = 443;

    // Print new value
    printf("Updated Port value: %d\n", port);

    return 0;
}