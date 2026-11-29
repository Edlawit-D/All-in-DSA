import datetime
import math
import turtle

# Configuration Constants
CLOCK_RADIUS = 220
BG_COLOR = "#1E1E2E"
FACE_COLOR = "#F8F8F2"
BORDER_COLOR = "#44475A"
TEXT_COLOR = "#282A36"
HOUR_HAND_COLOR = "#282A36"
MINUTE_HAND_COLOR = "#44475A"
SECOND_HAND_COLOR = "#FF5555"


def setup_screen():
    """Initialize and configure the turtle graphics window."""
    screen = turtle.Screen()
    screen.title("Python Analog Clock")
    screen.bgcolor(BG_COLOR)
    screen.setup(width=600, height=650)
    # Turn off automatic animation to prevent flickering during redraws
    screen.tracer(0)
    return screen


def create_pen(visible=False):
    """Create and return a configured turtle pen."""
    pen = turtle.Turtle()
    pen.hideturtle()
    pen.speed(0)
    if visible:
        pen.showturtle()
    return pen


def draw_face(face_pen):
    """Draw the static clock dial, tick marks, and numbers 1-12."""
    face_pen.clear()

    # Draw outer rim and clock face background
    face_pen.penup()
    face_pen.goto(0, -CLOCK_RADIUS)
    face_pen.pendown()
    face_pen.pensize(6)
    face_pen.color(BORDER_COLOR, FACE_COLOR)
    face_pen.begin_fill()
    face_pen.circle(CLOCK_RADIUS)
    face_pen.end_fill()

    # Draw 60 tick marks (hour marks are thicker and longer)
    for tick in range(60):
        # Convert tick index to mathematical angle (0 rad is 3 o'clock, counter-clockwise)
        angle_rad = math.radians(90 - tick * 6)
        is_hour = tick % 5 == 0

        outer_r = CLOCK_RADIUS - 12
        inner_r = CLOCK_RADIUS - (26 if is_hour else 18)

        x_start = inner_r * math.cos(angle_rad)
        y_start = inner_r * math.sin(angle_rad)
        x_end = outer_r * math.cos(angle_rad)
        y_end = outer_r * math.sin(angle_rad)

        face_pen.penup()
        face_pen.goto(x_start, y_start)
        face_pen.pendown()
        face_pen.pensize(3 if is_hour else 1)
        face_pen.pencolor(TEXT_COLOR)
        face_pen.goto(x_end, y_end)

    # Draw hour numbers 1 through 12
    number_radius = CLOCK_RADIUS - 48
    face_pen.pencolor(TEXT_COLOR)
    for hour in range(1, 13):
        angle_rad = math.radians(90 - hour * 30)
        x = number_radius * math.cos(angle_rad)
        # Offset y slightly downward so text centers vertically on its coordinate
        y = (number_radius * math.sin(angle_rad)) - 11

        face_pen.penup()
        face_pen.goto(x, y)
        face_pen.write(str(hour), align="center", font=("Arial", 16, "bold"))


def draw_hand(hand_pen, angle_deg, length, width, color, tail_length=0):
    """
    Draw a single clock hand from the center (0, 0).
    angle_deg: Clockwise degrees from 12 o'clock (0° = up, 90° = right).
    """
    # Convert clockwise-from-12 angle to standard Cartesian angle (counter-clockwise from 3 o'clock)
    cartesian_rad = math.radians(90 - angle_deg)

    end_x = length * math.cos(cartesian_rad)
    end_y = length * math.sin(cartesian_rad)

    # Optional counterweight tail extending opposite to the hand direction
    start_x = -tail_length * math.cos(cartesian_rad)
    start_y = -tail_length * math.sin(cartesian_rad)

    hand_pen.penup()
    hand_pen.goto(start_x, start_y)
    hand_pen.pendown()
    hand_pen.pensize(width)
    hand_pen.pencolor(color)
    hand_pen.goto(end_x, end_y)


def draw_digital_readout(hand_pen, now):
    """Render a clean digital time and date display below the clock face."""
    hand_pen.penup()
    hand_pen.goto(0, -CLOCK_RADIUS - 45)
    hand_pen.pencolor("#F8F8F2")
    time_str = now.strftime("%I:%M:%S %p  |  %a, %b %d, %Y")
    hand_pen.write(time_str, align="center", font=("Courier", 14, "bold"))


def update_clock(screen, hand_pen):
    """Calculate current hand angles, redraw dynamic elements, and schedule next frame."""
    now = datetime.datetime.now()

    # Smooth continuous values for natural hand movement
    seconds = now.second + (now.microsecond / 1_000_000)
    minutes = now.minute + (seconds / 60.0)
    hours = (now.hour % 12) + (minutes / 60.0)

    # Clockwise degrees from 12 o'clock
    second_angle = seconds * 6.0  # 360° / 60s = 6° per second
    minute_angle = minutes * 6.0  # 360° / 60m = 6° per minute
    hour_angle = hours * 30.0  # 360° / 12h = 30° per hour

    # Clear only the moving hands and digital readout
    hand_pen.clear()

    # Draw Hour, Minute, and Second hands
    draw_hand(
        hand_pen, hour_angle, CLOCK_RADIUS * 0.52, width=7, color=HOUR_HAND_COLOR
    )
    draw_hand(
        hand_pen,
        minute_angle,
        CLOCK_RADIUS * 0.76,
        width=5,
        color=MINUTE_HAND_COLOR,
    )
    draw_hand(
        hand_pen,
        second_angle,
        CLOCK_RADIUS * 0.85,
        width=2,
        color=SECOND_HAND_COLOR,
        tail_length=25,
    )

    # Draw center pivot cap
    hand_pen.penup()
    hand_pen.goto(0, 0)
    hand_pen.dot(14, SECOND_HAND_COLOR)
    hand_pen.dot(6, FACE_COLOR)

    # Draw bonus digital readout
    draw_digital_readout(hand_pen, now)

    # Push all buffered drawings to the screen at once
    screen.update()

    # Schedule next refresh in 100ms (10 FPS) for smooth second-hand motion
    # Catch TclError in case the user closes the window while a callback is queued
    try:
        screen.ontimer(lambda: update_clock(screen, hand_pen), 100)
    except turtle.Terminator:
        pass


def main():
    screen = setup_screen()

    # Separate pens: face_pen draws once; hand_pen clears and redraws every tick
    face_pen = create_pen()
    hand_pen = create_pen()

    draw_face(face_pen)
    update_clock(screen, hand_pen)

    # Keep the graphics window open until closed by the user
    screen.mainloop()


if __name__ == "__main__":
    main()
