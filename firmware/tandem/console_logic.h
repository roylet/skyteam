// Lamp rules for the Tandem console. Plain C++, so it can be tested on a PC.
#pragma once
#include <stdint.h>

enum Colour : uint8_t { OFF, BLUE, GOLD, RED, GREEN, AMBER };

const uint8_t LED_COUNT = 30;

// One chain, all cut from the 60 LED/m roll:
//   0-6   left strip,  front to back  (rows 2-8)
//   7-17  speed arc, 11 single LEDs, left to right around the horizon
//   18-24 right strip, back to front  (rows 8-2)
//   25-29 brake strip, front to back  (rows 3-7)
inline uint8_t leftLed(uint8_t row) { return row - 2; }
// Arc step 0 sits between the numbers 2 and 3, and step 10 is past the 12.
inline uint8_t arcLed(uint8_t step) { return 7 + step; }
inline uint8_t rightLed(uint8_t row) { return 18 + (8 - row); }
inline uint8_t brakeLed(uint8_t row) { return 25 + (row - 3); }

// Index 0 is the first switch to be used: 1/2 for gear and flaps, 2 for brakes.
struct Switches {
  bool gear[3];
  bool flap[4];
  bool brake[3];
};

const uint8_t GEAR_ROW[3] = {8, 6, 4};
const uint8_t FLAP_ROW[4] = {8, 6, 4, 2};
const uint8_t BRAKE_ROW[3] = {7, 5, 3};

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
  if (brake) leds[brakeLed(BRAKE_ROW[brake - 1])] = RED;
}
