距離 = 0
serial.redirect_to_usb()

def on_forever():
    global 距離
    距離 = 975 - 1.35 * pins.analog_read_pin(AnalogReadWritePin.P1)
    serial.write_number(距離)
    serial.write_line("")
    if 距離 < 70:
        basic.show_arrow(ArrowNames.EAST)
    elif 距離 > 300:
        basic.show_arrow(ArrowNames.WEST)
    else:
        basic.show_arrow(ArrowNames.NORTH)
basic.forever(on_forever)
