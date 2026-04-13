#include <stdio.h>
#include <string.h>

int main() {
    char buffer[16];
    char input[100];

    printf("Enter some text: ");
    scanf("%s", input);

    // Unsafe copy
    strcpy(buffer, input);

    printf("Buffer content: %s\n", buffer);

    return 0;
}

/*
Answers:

1. What happens with long input?
   If the input exceeds 16 characters, it overflows the buffer,
   overwriting adjacent memory. This may cause crashes or unpredictable behavior.

2. Why is this dangerous?
   Buffer overflow can overwrite important memory, allowing attackers
   to execute malicious code or crash the program (security vulnerability).

3. How would you fix it?
   - Use safer functions like strncpy()
   - Limit input size using scanf("%15s", input)
   - Use fgets() instead of scanf
*/