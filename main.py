import turtle, random, math, time

# ------------------------------------------------------------
# Window setup
# ------------------------------------------------------------
wn = turtle.Screen()
wn.bgcolor("black")
wn.setup(width=900, height=700)
wn.tracer(0, 0)

# ------------------------------------------------------------
# Random helpers
# ------------------------------------------------------------
def random_color():
    # Random bright colors for fireworks
    return random.choice(['red','orange','yellow','white','magenta','cyan','lime','blue','purple','gold'])

def random_shape():
    # Random turtle shapes for explosion particles
    return random.choice(['circle','square','triangle','classic','turtle'])

# ------------------------------------------------------------
# Launch path with gravity (firework rocket going up)
# ------------------------------------------------------------
def move(speed, angle, startx, size, color):
    t = turtle.Turtle(visible=False)
    t.shape(random_shape())
    t.speed(0)
    t.penup()
    t.turtlesize(size)
    t.color(color)

    # Start at bottom
    t.goto(startx, -260)
    t.showturtle()

    # Basic projectile motion
    angle = math.radians(angle)
    vx = speed * math.cos(angle)
    vy = speed * math.sin(angle)
    g = 300         # gravity strength
    dt = 0.02       # frame time

    x, y = startx, -260
    for _ in range(500):
        # Stop when rising stops or out of bounds
        if vy <= 0 or not (-400 < x < 400) or y >= 400:
            break

        # Update position
        x += vx * dt
        vy -= g * dt
        y += vy * dt

        t.goto(x, y)
        wn.update()
        time.sleep(dt)

    t.hideturtle()
    return t.xcor(), t.ycor()  # return explosion point

# ------------------------------------------------------------
# Explosion rings (stamped shapes forming a circle)
# ------------------------------------------------------------
def explode(x, y, r, size, base_color, rings, pieces):
    t = turtle.Turtle(visible=False)
    t.speed(0)
    t.penup()
    t.turtlesize(size)

    # Optional color switches in middle rings
    switch1 = random.randint(2, rings) if random.random() < 0.65 else -1
    switch1_color = random_color() if switch1 != -1 else None

    switch2 = random.randint(2, rings) if random.random() < 0.35 else -1
    if switch2 == switch1:
        switch2 = (switch2 % rings) + 1
    switch2_color = random_color() if switch2 != -1 else None

    for ring in range(1, rings + 1):
        t.goto(x, y - r * ring)
        t.setheading(0)
        t.shape(random_shape())  # each ring gets a new shape

        # Decide color of this ring
        if ring == switch1:
            t.color(switch1_color)
        elif ring == switch2:
            t.color(switch2_color)
        else:
            t.color(base_color)

        # Lay down ring stamps
        for _ in range(pieces):
            t.stamp()
            t.circle(r * ring, 360 / pieces)

    wn.update()

    # Fade explosion after delay
    wn.ontimer(lambda: (t.clearstamps(), wn.update()), 700)

# ------------------------------------------------------------
# Launch full firework (rocket + explosion)
# ------------------------------------------------------------
def launch_firework():
    # Launch upward and get the explosion point
    px, py = move(
        speed=random.randint(150, 300),
        angle=random.randint(80, 100),
        startx=random.randint(-360, 360),
        size=random.uniform(0.18, 0.7),
        color=random_color()
    )

    # Create explosion at peak
    explode(
        x=px,
        y=py,
        r=random.randint(10, 36),
        size=random.uniform(0.06, 0.35),
        base_color=random_color(),
        rings=random.randint(3, 7),
        pieces=random.randint(8, 30),
    )

# ------------------------------------------------------------
# Run fireworks repeatedly on timer
# ------------------------------------------------------------
def schedule_fireworks(count=10, delay=700):
    if count <= 0:
        return
    launch_firework()
    wn.ontimer(lambda: schedule_fireworks(count - 1, delay), delay)

# ------------------------------------------------------------
# Draw random background stars
# ------------------------------------------------------------
def draw_stars():
    t = turtle.Turtle(visible=False)
    t.penup()
    t.color("white")
    for _ in range(50):
        t.goto(random.randint(-440, 440), random.randint(-20, 340))
        t.dot(random.randint(1, 3))

# ------------------------------------------------------------
# Auto-run everything
# ------------------------------------------------------------
draw_stars()
wn.update()

schedule_fireworks(12, 700)

try:
    # Keep animation updating
    while True:
        wn.update()
        time.sleep(0.01)
except turtle.Terminator:
    pass
