// Lamp rules for the Tandem console. Plain C++, so it can be tested on a PC.
#pragma once
#include <stdint.h>

enum Colour : uint8_t { OFF, BLUE, GOLD, RED, GREEN, AMBER };

const uint8_t LED_COUNT = 29;

// One chain, all cut from the 60 LED/m roll:
//   0-5   left strip,  front to back  (rows 1-6)
//   6-16  speed arc, 11 single LEDs, left to right under the horizon
//   17-23 right strip, back to front  (rows 6-0)
//   24-28 brake strip, front to back  (rows 0-4)
inline uint8_t leftLed(uint8_t row) { return row - 1; }
// Arc step 0 sits between the numbers 2 and 3, and step 10 is past the 12.
inline uint8_t arcLed(uint8_t step) { return 6 + step; }
inline uint8_t rightLed(uint8_t row) { return 17 + (6 - row); }
inline uint8_t brakeLed(uint8_t row) { return 24 + row; }

// Index 0 is the first switch to be used: 1/2 for gear and flaps, 2 for brakes.
struct Switches {
  bool gear[3];
  bool flap[4];
  bool brake[3];
};

const uint8_t GEAR_ROW[3] = {6, 4, 2};
const uint8_t FLAP_ROW[4] = {6, 4, 2, 0};
const uint8_t BRAKE_ROW[3] = {5, 3, 1};
const uint8_t SCALE_ROW[3] = {4, 2, 0};

// How many switches are on, counting from the first with no gap.
inline uint8_t inOrder(const bool *on, uint8_t count) {
  uint8_t n = 0;
  while (n < count && on[n]) n++;
  return n;
}

// Fills leds[] for this moment. blink alternates between true and false.
inline void render(const Switches &s, bool blink, Colour leds[LED_COUNT]) {
  for (uint8_t i = 0; i < LED_COUNT; i++) leds[i] = OFF;

  // Landing gear works in any order.
  uint8_t gear = 0;
  for (uint8_t i = 0; i < 3; i++) {
    if (!s.gear[i]) continue;
    gear++;
    leds[leftLed(GEAR_ROW[i])] = GREEN;
  }

  // Flaps and brakes must go in order. A switch that jumps ahead blinks red.
  uint8_t flap = inOrder(s.flap, 4);
  for (uint8_t i = 0; i < 4; i++)
    if (s.flap[i]) leds[rightLed(FLAP_ROW[i])] = i < flap ? GREEN : (blink ? RED : OFF);
  uint8_t brake = inOrder(s.brake, 3);
  for (uint8_t i = 0; i < 3; i++)
    if (s.brake[i]) leds[leftLed(BRAKE_ROW[i])] = i < brake ? AMBER : (blink ? RED : OFF);

  // Speed arc.
  leds[arcLed(2 + gear)] = BLUE;  // starts between 4 and 5
  leds[arcLed(6 + flap)] = GOLD;  // starts between 8 and 9

  // Brake scale: between 2 and 3, between 4 and 5, then past 6.
  if (brake) leds[brakeLed(SCALE_ROW[brake - 1])] = RED;
}
