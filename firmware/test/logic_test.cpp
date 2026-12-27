// g++ -std=c++11 -Wall -o /tmp/logic_test firmware/test/logic_test.cpp && /tmp/logic_test
#include "../tandem/console_logic.h"
#include <cstdio>
#include <cstdlib>
#define CHECK(x) do { if (!(x)) { printf("FAIL line %d: %s\n", __LINE__, #x); exit(1); } } while (0)
int main() {
  Colour a[LED_COUNT], b[LED_COUNT];
  // Every switch combination: one steady blue and one steady gold on the arc, red only on the brake scale, lamps match switches.
  for (int m = 0; m < 1024; m++) {
    Switches s;
    int gear = 0;
    for (int i = 0; i < 3; i++) gear += s.gear[i] = m >> i & 1;
    for (int i = 0; i < 4; i++) s.flap[i] = m >> (3 + i) & 1;
    for (int i = 0; i < 3; i++) s.brake[i] = m >> (7 + i) & 1;
    render(s, true, a); render(s, false, b);
    int flaps = inOrder(s.flap, 4), brakes = inOrder(s.brake, 3);
    for (int i = 0; i <= 10; i++) {
      Colour want = i == 2 + gear ? BLUE : i == 6 + flaps ? GOLD : OFF;
      CHECK(a[7 + i] == want && b[7 + i] == want);
    }
    // Brake strip, front to back: past 6, unused, 4|5, unused, 2|3.
    for (int i = 0; i < 5; i++) {
      Colour want = brakes && i == 6 - 2 * brakes ? RED : OFF;
      CHECK(a[25 + i] == want && b[25 + i] == want);
    }
    for (int i = 0; i < 3; i++) CHECK((a[leftLed(GEAR_ROW[i])] == GREEN) == s.gear[i]);
    for (int i = 0; i < 4; i++) {
      Colour want = !s.flap[i] ? OFF : i < flaps ? GREEN : RED;
      CHECK(a[rightLed(FLAP_ROW[i])] == want);
      if (want == RED) CHECK(b[rightLed(FLAP_ROW[i])] == OFF);
    }
    for (int i = 0; i < 3; i++) CHECK(a[leftLed(BRAKE_ROW[i])] == (!s.brake[i] ? OFF : i < brakes ? AMBER : RED));
  }
  // No two lamps may share a place on the chain.
  int used[LED_COUNT] = {0};
  for (int r = 2; r <= 8; r++) { used[leftLed(r)]++; used[rightLed(r)]++; }
  for (int i = 0; i <= 10; i++) used[arcLed(i)]++;
  for (int r = 3; r <= 7; r++) used[brakeLed(r)]++;
  for (int i = 0; i < LED_COUNT; i++) CHECK(used[i] == 1);
  puts("All 1024 switch combinations pass.");
}
