# Marble Contraption

**Middle School CS | Sim Lab | This week**

Build a contraption where one thing starts the next. A marble starts at the top, and something has to
happen at every step on its way to the cup. Each day you add a new Sim Lab part.

Name your design `LastName_Contraption`.

**Why:** next week you design your own game from scratch. This week you try every part you might want.

## Static or dynamic?

- **Static:** stays exactly where you put it. Ramps, walls, the frame, the cup
- **Dynamic:** falls, rolls, and gets knocked around. The marble, and anything on a connector that moves

Press Play and your ramp falls? It is dynamic. Make it static.

---

## Monday: Static ramps, plus review

1. Build a tall ramp path and a cup. Make all of it **static**
2. Put a marble at the top. Make it **dynamic**
3. **Axle (review):** a paddle with a continuous motor that the marble passes
4. **Slider (review):** a pusher that moves the marble to the next ramp

**Check:** does the marble reach the cup 3 times in a row?

## Tuesday: Pivot connector

A pivot joins two shapes at one point. The moving shape can swing in any direction inside a cone, like a
ball and socket. The part it hangs from is static. The swinging part is dynamic.

Add one step that would not work without the pivot:

- **Swinging door:** a flap hangs from a static bar across the ramp. The marble pushes through
- **Wrecking ball:** a ball hangs from a pivot, pulled back. At Play it swings and knocks the marble on
- **Tipping cup:** a cup on a pivot catches the marble, tips, and dumps it onto the next ramp

**Check:** does the marble make it through 3 times in a row?

**Challenge:** can a pivot connector take a motor? Test it and tell the class.

## Wednesday: Tracer and field sensor

1. **Tracer:** attach it to the marble and press Play. It draws the marble's path. Use it to find where
   the marble goes wrong. Screenshot it for Friday
2. **Field sensor:** place it where the marble arrives. Code the controller so the sensor starts a motor
   when the marble gets there

**Check:** does the motor wait until the marble arrives?

## Thursday: IMU sensor and finish

1. **IMU sensor:** it measures tilt and movement. Put it on something that tips, like your seesaw. Code
   it so something happens when it tips
2. Finish: **at least 5 steps, each using a different part**

**Check:** does it run start to finish 3 times in a row?

## Friday: Quiz and show

Quiz on the Sim Lab parts, then show your contraption to a partner.

---

## Working ahead?

- A second marble that your contraption releases at the end
- A key press that starts the contraption
- Start sketching your game idea for next week

## Turn it in Friday

A screenshot of your contraption, a screenshot of your tracer line, and your Tinkercad link.

## Graded on

A contraption with at least 5 steps, each using a different part (axle, slider, pivot, field sensor, IMU
sensor), with static parts that stay put. It runs start to finish 3 times in a row.
