from microbit import *
import radio

radio.on()
radio.config(group=42)

display.show(Image.HEART)

# A lijnvolgen
# B stoppen lijnvolgen
pin12.set_pull(pin12.PULL_UP)
pin13.set_pull(pin13.PULL_UP)

CwasIngedrukt = False
DwasIngedrukt = False

while True:
    # read_analog > waarde tussen 0 en 1023
    x = pin1.read_analog()
    y = pin2.read_analog()
    c = pin12.read_digital()
    d = pin13.read_digital()

    radio.send(str(x) + "," + str(y))

    if button_a.was_pressed():
        radio.send("A")

    if button_b.was_pressed():
        radio.send("B")

    if c == 0 and not CwasIngedrukt:
        radio.send("C")
    CwasIngedrukt = c == 0

    if d == 0 and not DwasIngedrukt:
        radio.send("D")
    DwasIngedrukt = d == 0
    # bovenste knop > rainbow

    sleep(100)
