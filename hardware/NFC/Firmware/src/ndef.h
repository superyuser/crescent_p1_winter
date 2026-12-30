#ifndef CRESCENT_NDEF_H
#define CRESCENT_NDEF_H
#include <stdint.h>
#include <stddef.h>
#include <string.h>
/* One well-known short URI record. Identifier 0x04 supplies https://.
 * Intentionally unroutable. Set the host/path only after verifying ownership. */
#define TAP_PATH "example.invalid/crescent/A01"
#define TAP_SIZE (5u + sizeof(TAP_PATH)-1u)
_Static_assert(sizeof(TAP_PATH) <= 255u, "URL exceeds short-record payload");
static inline size_t build_uri(uint8_t out[TAP_SIZE])
{
    const uint8_t header[5] = {0xd1, 1, (uint8_t)sizeof(TAP_PATH), 0x55, 0x04};
    memcpy(out, header, sizeof(header));
    memcpy(out + sizeof(header), TAP_PATH, sizeof(TAP_PATH)-1);
    return TAP_SIZE;
}
#endif
