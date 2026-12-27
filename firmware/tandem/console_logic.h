// Lamp rules for the Tandem console. Plain C++, so it can be tested on a PC.
#pragma once
#include <stdint.h>

enum Colour : uint8_t { OFF, BLUE, GOLD, RED, GREEN, AMBER };

const uint8_t LED_COUNT = 25;

// The strip is one chain in three pieces, all cut from the 60 LED/m roll:
//   0-6   left strip,  front to back  (rows 2-8)
//   7-17  spine strip, back to front  (rows 10-0)
//   18-24 right strip, front to back  (rows 2-8)
inline uint8_t leftLed(uint8_t row) { return row - 2; }
inline uint8_t spineLed(uint8_t row) { return 7 + (10 - row); }
inline uint8_t rightLed(uint8_t row) { return 18 + (row - 2); }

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

  // Speed tape. Row r sits between the numbers r+2 and r+3.
  leds[spineLed(2 + gear)] = BLUE;  // starts between 4 and 5
  leds[spineLed(6 + flap)] = GOLD;  // starts between 8 and 9
  if (brake) {                      // between 2|3, 4|5, then 6|7
    uint8_t led = spineLed(2 * (brake - 1));
    // Blue and red can share a lamp, and then take turns.
    if (leds[led] == OFF || blink) leds[led] = RED;
  }
}
