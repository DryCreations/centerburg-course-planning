# Sim Lab Parts Quiz: Friday Dec 11

**Teacher-only file.** 20 multiple-choice questions, 1 point each. For Google Forms: copy each question and
its four choices. The answer key is at the bottom.

**Check before giving it:** Tinkercad's help pages were blocked from where this was written, so the
sensor questions (8 to 10) describe the field sensor and IMU sensor in general terms. Read them against what
the parts actually do in Sim Lab and adjust the wording if needed.

---

**1.** Which connector lets a shape spin around one line, like a wheel on a car?

- A. Slider connector
- B. Axle connector
- C. Tracer
- D. Pivot connector

**2.** You want a wrecking ball that can swing in any direction. Which connector joins it to the arm?

- A. Pivot connector
- B. Slider connector
- C. Tracer
- D. Field sensor

**3.** Which connector moves a part in a straight line, like an elevator or a sliding door?

- A. Axle connector
- B. Pivot connector
- C. Slider connector
- D. IMU sensor

**4.** What does the tracer do?

- A. It makes a shape move faster
- B. It locks a shape in place
- C. It counts how many times a ball hits it
- D. It draws the path a part follows

**5.** You want a paddle wheel that keeps spinning the whole time. Which motor type do you pick?

- A. Servo
- B. Continuous
- C. Stepper
- D. None

**6.** You want a gate that turns to one angle and stops. Which motor type do you pick?

- A. Continuous
- B. None
- C. Servo
- D. Stepper

**7.** Your paddle wheel spins, but the ball stops it dead. What should you raise?

- A. The torque
- B. The size of the ball
- C. The number of connectors
- D. The tracer length

**8.** What does a field sensor do in your machine?

- A. It measures how far a part has tipped over to one side
- B. It detects when something enters its area
- C. It draws the ball's path
- D. It spins a motor by itself

**9.** What does an IMU sensor measure?

- A. Whether a key is pressed
- B. The color of a shape
- C. How a part tilts and moves
- D. How long the simulation has run

**10.** You want a motor to start only when the ball arrives at the bottom of a ramp. What do you use?

- A. A field sensor and an if block in the controller code
- B. A tracer on the ramp
- C. A pivot connector on the motor
- D. A longer wait block at the start of the code, before the motor runs

**11.** Where do you write the code that runs your motors and sensors?

- A. In the shape's color settings
- B. In the controller, with Edit code
- C. In the tracer
- D. On the workplane in the 3D design view, under the shapes

**12.** Your ramp falls over as soon as you press Play. What is the fix?

- A. Add a tracer
- B. Make the ramp bigger
- C. Add a motor to it
- D. Make the ramp static

**13.** Which parts of your contraption should be static?

- A. The marble
- B. A swinging door
- C. The ramps and walls
- D. A paddle wheel spun by a motor on an axle

**14.** You want the marble to roll and fall. What setting does the marble need?

- A. Static
- B. Dynamic
- C. Locked
- D. Hidden

**15.** How does a pivot connector let a part move?

- A. Swinging in a cone around one point
- B. Sliding in a straight line
- C. Spinning around one line only
- D. It does not let the part move at all, it locks it in place

**16.** Your marble keeps missing the next ramp. Which part helps you see exactly where it goes?

- A. A slider
- B. A pivot
- C. A static wall
- D. A tracer

**17.** In the controller code, which block keeps checking the sensor the whole time the simulation runs?

- A. on start
- B. forever
- C. wait
- D. on key press

**18.** What does "set drive strength Paddle to 0 %" do?

- A. Spins the paddle as fast as it can
- B. Deletes the paddle
- C. Turns the paddle's motor off
- D. Makes the paddle static

**19.** Your motor starts the moment you press Play, before the marble gets there. What is the fix?

- A. In on start, set the motor's drive strength to 0
- B. Make the marble static
- C. Delete the field sensor
- D. Add a tracer to the motor so you can watch it spin at the start

**20.** The marble gets stuck on top of a swinging door. What is the best first thing to try?

- A. Make the door static
- B. Make the ramp before it steeper
- C. Delete the pivot connector and glue the door to the frame
- D. Turn off gravity

---

## Answer key

| Q | Answer | Q | Answer | Q | Answer | Q | Answer |
|---|---|---|---|---|---|---|---|
| 1 | B | 6 | C | 11 | B | 16 | D |
| 2 | A | 7 | A | 12 | D | 17 | B |
| 3 | C | 8 | B | 13 | C | 18 | C |
| 4 | D | 9 | C | 14 | B | 19 | A |
| 5 | B | 10 | A | 15 | A | 20 | B |

**Answer spread:** A 5, B 7, C 5, D 3. The CSV for Google Forms is `quiz.csv`.
