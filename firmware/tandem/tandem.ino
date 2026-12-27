// Tandem two-seat dice console. Board: Arduino Nano (ATmega328P).
// Library: Adafruit NeoPixel (Library Manager).
#include <Adafruit_NeoPixel.h>
#include "console_logic.h"

// Each switch connects its pin to GND when on. No resistors needed.
const uint8_t GEAR_PIN[3] = {2, 3, 4};       // 1/2, 3/4, 5/6
const uint8_t FLAP_PIN[4] = {5, 6, 7, 8};    // 1/2, 2/3, 4/5, 5/6
const uint8_t BRAKE_PIN[3] = {9, 10, 11};    // 2, 4, 6
const uint8_t DATA_PIN = 12;

const uint8_t BRIGHTNESS = 50;  // 0-255. Higher drains the batteries faster.
const uint16_t BLINK_MS = 400;
const uint16_t FRAME_MS = 20;   // also hides switch bounce

Adafruit_NeoPixel strip(LED_COUNT, DATA_PIN, NEO_GRB + NEO_KHZ800);

uint32_t rgb(Colour c) {
  switch (c) {
    case BLUE:  return strip.Color(0, 60, 255);
    case GOLD:  return strip.Color(255, 90, 0);
    case RED:   return strip.Color(255, 0, 0);
    case GREEN: return strip.Color(0, 200, 40);
    case AMBER: return strip.Color(255, 140, 0);
    default:    return 0;
  }
}

void lampTest() {
  for (uint8_t i = 0; i < LED_COUNT; i++) {
    strip.clear();
    strip.setPixelColor(i, strip.Color(160, 160, 160));
    strip.show();
    delay(40);
  }
}

void setup() {
  for (uint8_t p : GEAR_PIN) pinMode(p, INPUT_PULLUP);
  for (uint8_t p : FLAP_PIN) pinMode(p, INPUT_PULLUP);
  for (uint8_t p : BRAKE_PIN) pinMode(p, INPUT_PULLUP);
  strip.begin();
  strip.setBrightness(BRIGHTNESS);
  lampTest();
}

void loop() {
  Switches s;
  for (uint8_t i = 0; i < 3; i++) s.gear[i] = digitalRead(GEAR_PIN[i]) == LOW;
  for (uint8_t i = 0; i < 4; i++) s.flap[i] = digitalRead(FLAP_PIN[i]) == LOW;
  for (uint8_t i = 0; i < 3; i++) s.brake[i] = digitalRead(BRAKE_PIN[i]) == LOW;

  Colour leds[LED_COUNT];
  render(s, (millis() / BLINK_MS) % 2 == 0, leds);
  for (uint8_t i = 0; i < LED_COUNT; i++) strip.setPixelColor(i, rgb(leds[i]));
  strip.show();
  delay(FRAME_MS);
}
