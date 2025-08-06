

from drv import DRV


def main():
    die = DRV({1:1/6, 2:1/6, 3:1/6, 4:1/6, 5:1/6, 6:1/6})
    p5 = die[5]
    p7 = die[7]
    print(p5)
    print(p7)

    print("Expected Value: ", die.E())  # E[die] - the expected value of "die"

    twodie = die + die

    print("E[twodie]: ", twodie.E())   # E[X + Y] = E[X] + E[Y]
    print(twodie.dist)
    twodie.plot()

    threedie = die + die + die # !!!
    threedie.plot()

    X = DRV({1:.60, 3:.40})
    Y = DRV({0:.20, 2:.50, 5:0.30})
    Z = X + Y

    print("E[Z]: ", Z.E())
    print("Z: ", Z.dist)











main()