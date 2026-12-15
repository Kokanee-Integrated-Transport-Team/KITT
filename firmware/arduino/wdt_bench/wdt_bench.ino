// wdt_bench.ino
// Bench test, NOT for normal running: does this Mega's bootloader come back after a watchdog reset?
//
// kitt_mega's watchdog (avr/wdt.h) resets a stalled sketch. After a watchdog reset the AVR keeps the watchdog
// running with its shortest timeout (about 16 ms) until software turns it off. A Mega 2560 bootloader that does
// not turn it off resets itself over and over, and the sketch never starts again; only a power cycle ends it.
// This sketch provokes three watchdog resets on purpose and reports whether the Mega comes back each time.
//
// USB serial, 115200 baud. Expected output (PASS):
//   READY wdt_bench 1
//   BOOT power  start 1          (or external, after a DTR reset)
//   stalling on purpose: the watchdog should reset the Mega within 2 s
//   READY wdt_bench 1
//   BOOT watchdog  start 2
//   ... (starts 3 and 4) ...
//   PASS: the Mega came back after 3 watchdog resets
// FAIL: the output stops after a "stalling" line and nothing more comes for 10 s. Recover: unplug the Mega's
// USB for a few seconds (a power-on reset clears the watchdog), plug it back in, and flash kitt_mega without
// the watchdog (or the backup in ~/firmware-backups). Never enable the watchdog in kitt_mega on that board.
//
// Nothing here drives a pin. The Mega is reset only by its own watchdog.

#include <avr/wdt.h>

const unsigned long kUsbBaud = 115200;
const uint8_t kWatchdogResets = 3;
const uint32_t kMagic = 0x4B495454UL;   // "KITT": the counters below are valid (survive a reset, not power-off)

uint8_t resetCause __attribute__((section(".noinit")));
uint32_t magic __attribute__((section(".noinit")));
uint8_t starts __attribute__((section(".noinit")));

void earlyWatchdogOff() __attribute__((naked, used, section(".init3")));
void earlyWatchdogOff() {
  resetCause = MCUSR;
  MCUSR = 0;
  wdt_disable();
}

void setup() {
  Serial.begin(kUsbBaud);
  if (magic != kMagic || (resetCause & _BV(PORF))) {   // power-on: start counting afresh
    magic = kMagic;
    starts = 0;
  }
  starts++;   // every start after the first follows one of this sketch's stalls

  Serial.println(F("READY wdt_bench 1"));
  Serial.print(F("BOOT "));
  if (resetCause & _BV(WDRF)) Serial.print(F("watchdog"));
  else if (resetCause & _BV(BORF)) Serial.print(F("brownout"));
  else if (resetCause & _BV(EXTRF)) Serial.print(F("external"));
  else if (resetCause & _BV(PORF)) Serial.print(F("power"));
  else Serial.print(F("unknown"));
  Serial.print(F("  start "));
  Serial.println(starts);

  if (starts > kWatchdogResets) {
    // Some bootloaders clear the reset flags, so the BOOT word may say "unknown": coming back is what counts.
    Serial.print(F("PASS: the Mega came back after "));
    Serial.print(starts - 1);
    Serial.println(F(" watchdog resets"));
    return;
  }
  delay(1000);   // time to read the lines (the watchdog is off here)
  Serial.println(F("stalling on purpose: the watchdog should reset the Mega within 2 s"));
  Serial.flush();
  wdt_enable(WDTO_2S);
  for (;;) {
    // a stall: wdt_reset() is never called
  }
}

void loop() {
}
