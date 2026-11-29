This `Readme.md` file is a code for a functional analog clock which works according to the current date and time at the user's computer.

**Requirements & Setup

*Python Version:** Python 3.x (with standard Tkinter / `turtle` support enabled).
*Dependencies:** None. Uses only Python's built-in standard library (`turtle`, `datetime`, `math`).

`turtle`- to create the window and draw any types of shapes and texts
`datetime`-is the nethod I have used to access the current date and time at the uses computer
`math`- to access the `math` methods which I have used to make the visual update  on the clock(the change on the angular positions of the pointers) when the clock shifts

**How to run
*open the `analog_clock.py` file in this same zip file and run it 
*close the graphics window when you want to exit

**Programs archtechture and workflow
The application is structured into modular functions that separate one-time static drawing from continuous real-time animation:

1. Initialization (`main()`, `setup_screen()`, `create_pen()`)
*`setup_screen()`** creates a `600x650` graphics window and calls `screen.tracer(0)` to disable automatic stroke-by-stroke animation, allowing frames to be buffered off-screen and displayed atomically.
**`create_pen()`** initializes two independent `turtle.Turtle` instances:
  * `face_pen`: Draws the static clock dial once at startup.
  * `hand_pen`: Clears and redraws only the moving hands and digital readout on every refresh.

2. Static Clock Face (`draw_face()`)
* Draws the outer circular border and dial centered at `(0, 0)` using `CLOCK_RADIUS`.
* Iterates through 60 positions around the dial (`tick % 5 == 0`) to draw longer, thicker hour markers and shorter, thinner minute markers.
* Positions hour numbers `1` through `12` evenly every `30°` around an inner radius using `math.cos()` and `math.sin()`.

3. Real-Time Angle & Coordinate Math (`update_clock()`, `draw_hand()`)
* **Continuous Proportional Motion:** On each tick, `datetime.datetime.now()` reads the local system time and computes floating-point values so all three hands move smoothly rather than jumping discretely:
  * `seconds = now.second + (now.microsecond / 1_000_000)` → advances at `6°` per second (`360° / 60`).
  * `minutes = now.minute + (seconds / 60.0)` → advances at `6°` per minute (`0.1°` per second).
  * `hours = (now.hour % 12) + (minutes / 60.0)` → advances at `30°` per hour (`0.5°` per minute).
*Coordinate Conversion:** Because analog clocks measure `0°` at 12 o'clock moving clockwise while standard trigonometry measures `0°` at 3 o'clock moving counter-clockwise, `draw_hand()` converts clock bearings into Cartesian radians using:
  $$\theta_{\text{cartesian}} = \text{radians}(90 - \theta_{\text{clock}})$$
  Endpoints are then projected onto the canvas via $(x, y) = (r\cos\theta, r\sin\theta)$.

4. Flicker-Free Event Loop (`screen.ontimer()`)
* Inside `update_clock()`, `hand_pen.clear()` removes only the previous frame's hands and digital text without touching the static clock face.
* After redrawing the hour, minute, and second hands (with a counterweight tail on the second hand), `screen.update()` pushes the complete frame to the screen at once.
* `screen.ontimer(..., 100)` schedules the next refresh in `100 ms` (10 FPS) asynchronously on Tkinter's event loop via `screen.mainloop()`, avoiding blocking `while` loops or `time.sleep()` calls.
* A `try ... except turtle.Terminator` block ensures the program exits cleanly without errors if the user closes the window while a timer callback is queued.

---

## Bonus Features Included

* **60-Tick Dial:** Differentiated major hour ticks and minor minute ticks around the perimeter.
* **Smooth Sweeping Motion:** Sub-second interpolation using microseconds for continuous hand movement.
* **Second-Hand Counterweight & Center Cap:** Styled second hand with a rear counterweight tail and dual-tone center pivot dot.
* **Digital Time & Date Readout (`draw_digital_readout()`):** Displays formatted 12-hour time (`AM/PM`), day of the week, and calendar date below the analog dial.

**included screenshots
*There is a `clock_working.png` showing how the clock woks while running with the user's repective time and date.





Name: Edlawit Desalegn
Id. No. : UGR/4703/17
Section:1