serial.redirectToUSB()
let 回 = 0
basic.forever(function () {
    serial.writeNumber(回)
    serial.writeLine("")
    if (input.acceleration(Dimension.Y) > 2000) {
        回 = 回 + 1
    } else {
        回 = 回 * 0.99
    }
})
