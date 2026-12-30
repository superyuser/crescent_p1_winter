#include <stdio.h>
#include <assert.h>
#include "src/ndef.h"
int main(void)
{
    uint8_t bytes[TAP_SIZE] = {0};
    size_t n = build_uri(bytes);
    assert(bytes[0]==0xd1 && bytes[1]==1 && bytes[2]+4u==n);
    assert(bytes[3]=='U' && bytes[4]==4 && n==5+strlen(TAP_PATH));
    assert(!memcmp(bytes+5,TAP_PATH,n-5));
    FILE *out=fopen("demo.ndef","wb");
    if (!out) return 1;
    if (fwrite(bytes,1,n,out)!=n) return 1;
    if (fclose(out)) return 1;
    printf("NDEF encoder PASS. %zu bytes. Decoded short URI https://%.*s\n",n,(int)n-5,bytes+5);
    return 0;
}
