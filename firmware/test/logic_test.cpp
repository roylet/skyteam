// g++ -std=c++11 -Wall -o /tmp/logic_test firmware/test/logic_test.cpp && /tmp/logic_test
#include "../tandem/console_logic.h"
#include <cstdio>
#include <cstdlib>
#define CHECK(x) do { if (!(x)) { printf("FAIL line %d: %s\n", __LINE__, #x); exit(1); } } while (0)
int main() {
  Colour a[LED_COUNT], b[LED_COUNT];
  // Every switch combination: exactly one gold lamp, blue always visible, lamps match switches.
  for (int m = 0; m < 1024; m++) {
    Switches s;
    int gear = 0;
    for (int i = 0; i < 3; i++) gear += s.gear[i] = m >> i & 1;
    for (int i = 0; i < 4; i++) s.flap[i] = m >> (3 + i) & 1;
    for (int i = 0; i < 3; i++) s.brake[i] = m >> (7 + i) & 1;
    render(s, true, a); render(s, false, b);
    int flaps = inOrder(s.flap, 4), brakes = inOrder(s.brake, 3);
    CHECK(b[spineLed(2 + gear)] == BLUE);
    CHECK(a[spineLed(6 + flaps)] == GOLD && b[spineLed(6 + flaps)] == GOLD);
    int red = 0; for (int r = 0; r <= 10; r++) red += a[spineLed(r)] == RED;
    CHECK(red == (brakes ? 1 : 0));
    if (brakes) CHECK(a[spineLed(2 * brakes - 2)] == RED);
    for (int i = 0; i < 3; i++) CHECK((a[leftLed(GEAR_ROW[i])] == GREEN) == s.gear[i]);
    for (int i = 0; i < 4; i++) {
      Colour want = !s.flap[i] ? OFF : i < flaps ? GREEN : RED;
      CHECK(a[rightLed(FLAP_ROW[i])] == want);
      if (want == RED) CHECK(b[rightLed(FLAP_ROW[i])] == OFF);
    }
    for (int i = 0; i < 3; i++) CHECK(a[leftLed(BRAKE_ROW[i])] == (!s.brake[i] ? OFF : i < brakes ? AMBER : RED));
  }
  puts("All 1024 switch combinations pass.");
}
