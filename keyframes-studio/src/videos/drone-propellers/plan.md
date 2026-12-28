# drone-propellers

Topic: why a drone has four propellers and two spin the other way
Language: Levantine Arabic
Viewer promise: understand how four propellers replace a tail and a rudder

## Hooks

Scores (1-5) are our judgment, not predicted views: understood fast / raises a question / drawable.

1. **Surprising result (picked):** لو مراوح الدرون الأربعة لفّوا بنفس الاتجاه، الدرون نفسه بيصير يلف متل البلبل. (5/5/5)
   Motion from frame 0, and the ending pays it off: the same effect is how it turns.
2. **Missing part:** الدرون ما عنده دفّة ولا ذيل. كيف بيلف بالهوا؟ (4/5/3)
3. **Direct question:** ليش الدرون إله أربع مراوح، وتنتين منهم بيلفّوا بالعكس؟ (5/4/4)

## Scenes (top-down drone unless noted; same drone throughout)

| # | Scene id | Anchor word | Visual | Beat words |
|---|----------|-------------|--------|------------|
| 1 | hook | لو | Photo of a real drone, then all four props turn one way, then the body spins out | الاتجاه، يلف، البلبل |
| 2 | why | ليش | Question mark over the spinning drone | |
| 3 | lift | كل | Side view: air arrows down, drone rises | لتحت، لفوق |
| 4 | torque | بس | One prop turns, body is pushed the opposite way | بالعكس |
| 5 | heli | الهليكوبتر | Helicopter side view, tail rotor highlighted | الذيل |
| 6 | pairs | الدرون | Two diagonal pairs in two colors, body locks still | يمين، شمال، ثابت |
| 7 | forward | بدك | Side view: rear props glow, drone tilts and moves | بيسرّعوا، فبيميل |
| 8 | turn | وبدك | One pair fast, one slow, body turns on purpose | تنتين، التوازن |
| 9 | payoff | يعني | Hook shot returns, now controlled; rudder and tail crossed out | يخربه، دفّة، ذيل |
| 10 | cta | تابع | Name as text + follow button (swap in the real logo when supplied) | |

Diagonal props share a direction; neighbours are opposite. Keep this right in every scene.

## Sources

- Opposite-spinning pairs cancel reaction torque; unequal speeds give pitch, roll and yaw:
  https://www.mathworks.com/help/simulink/supportpkg/parrot_ug/quadcopter-dynamics.html
- No tail rotor needed: https://en.wikipedia.org/wiki/Quadrotor
