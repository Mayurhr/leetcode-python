class Foo:
    def __init__(self):
        self.one = False
        self.two = False
    def first(self, printFirst: 'Callable[[], None]') -> None:
        printFirst()
        self.one = True

    def second(self, printSecond: 'Callable[[], None]') -> None:
        while not self.one:
            pass
        printSecond()
        self.two = True

    def third(self, printThird: 'Callable[[], None]') -> None:
        while not self.two:
            pass
        printThird()

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna