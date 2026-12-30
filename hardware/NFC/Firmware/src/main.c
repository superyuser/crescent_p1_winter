/* Crescent 20A. Non-bonding bench test for a Nordic development kit.
 * No recorder, charger control, keys, identifiers or customer data.
 * Build with a recent nRF Connect SDK that exposes BT_LE_ADV_OPT_CONN. */
#include <zephyr/kernel.h>
#include <zephyr/sys/util.h>
#include <zephyr/bluetooth/bluetooth.h>
#include <zephyr/bluetooth/conn.h>
#include <zephyr/bluetooth/gatt.h>
#include <zephyr/bluetooth/uuid.h>
#include <nfc_t2t_lib.h>
#include "ndef.h"
#define SETUP_ID BT_UUID_128_ENCODE(0x77e33201,0x95ea,0x4c41,0x904a,0x0acd2200a001)
#define CHECK_ID BT_UUID_128_ENCODE(0x77e33202,0x95ea,0x4c41,0x904a,0x0acd2200a001)
#define NAME CONFIG_BT_DEVICE_NAME
BUILD_ASSERT(sizeof(NAME) - 1 <= 29);
static K_SEM_DEFINE(tap_event, 0, 1);
static K_SEM_DEFINE(link_event, 0, 1);
static uint8_t ndef[TAP_SIZE];
static const struct bt_data ad[] = {
    BT_DATA_BYTES(BT_DATA_FLAGS, BT_LE_AD_GENERAL | BT_LE_AD_NO_BREDR),
    BT_DATA_BYTES(BT_DATA_UUID128_ALL, SETUP_ID),
};
static const struct bt_data scan_rsp[] = {
    BT_DATA(BT_DATA_NAME_COMPLETE, NAME, sizeof(NAME)-1)
};
static ssize_t read_bench(struct bt_conn *c, const struct bt_gatt_attr *attr,
                          void *buf, uint16_t len, uint16_t offset)
{
    static const char sample[] = "C20 OK";
    return bt_gatt_attr_read(c, attr, buf, len, offset, sample, sizeof(sample)-1);
}
BT_GATT_SERVICE_DEFINE(bench,
    BT_GATT_PRIMARY_SERVICE(BT_UUID_DECLARE_128(SETUP_ID)),
    BT_GATT_CHARACTERISTIC(BT_UUID_DECLARE_128(CHECK_ID), BT_GATT_CHRC_READ,
                           BT_GATT_PERM_READ_ENCRYPT, read_bench, NULL, NULL));
static void tag_event(void *context, nfc_t2t_event_t event, const uint8_t *data, size_t size)
{
    ARG_UNUSED(context); ARG_UNUSED(data); ARG_UNUSED(size);
    if (event == NFC_T2T_EVENT_FIELD_ON) {
        k_sem_give(&tap_event);
    }
}
static void connected(struct bt_conn *conn, uint8_t error)
{
    ARG_UNUSED(conn);
    if (!error) {
        printk("Connected. Read the encrypted bench characteristic.\n");
        k_sem_give(&link_event);
    }
}
static void disconnected(struct bt_conn *conn, uint8_t reason)
{
    ARG_UNUSED(conn); ARG_UNUSED(reason);
    printk("Disconnected. Tap again.\n");
}
BT_CONN_CB_DEFINE(links) = {.connected = connected, .disconnected = disconnected};
int main(void)
{
    const struct bt_le_adv_param *adv = BT_LE_ADV_PARAM(BT_LE_ADV_OPT_CONN,
                          BT_GAP_ADV_FAST_INT_MIN_2, BT_GAP_ADV_FAST_INT_MAX_2, NULL);
    int err = bt_enable(NULL);
    if (!err) err = nfc_t2t_setup(tag_event, NULL);
    if (!err) err = nfc_t2t_payload_set(ndef, build_uri(ndef));
    if (!err) err = nfc_t2t_emulation_start();
    if (err) { printk("Radio or NFC init failed (%d)\n", err); return err; }
    printk("Ready for NFC. No advertising until field detection.\n");
    while (1) {
        k_sem_take(&tap_event, K_FOREVER);
        k_sem_reset(&link_event);
        err = bt_le_adv_start(adv, ad, ARRAY_SIZE(ad), scan_rsp, ARRAY_SIZE(scan_rsp));
        if (err) {
            printk("Advertising unavailable (%d). Disconnect before another tap.\n", err);
            continue;
        }
        printk("Discoverable for up to 45 seconds.\n");
        if (k_sem_take(&link_event, K_SECONDS(45)) != 0) {
            err = bt_le_adv_stop();
            if (err) { printk("Advertising stop returned %d\n", err); }
        }
        /* An already connected link stays up. Ignore repeat polls in the same window. */
        k_sem_reset(&tap_event);
    }
}
