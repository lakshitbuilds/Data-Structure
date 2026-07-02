class GPS:
    def __init__(self):
        self.back_stack = []
        self.forward_stack = []
        self.current = None

    def visit(self, place):
        if self.current:
            self.back_stack.append(self.current)
        self.current = place
        self.forward_stack.clear()
        print("Current:", self.current)

    def back(self):
        if not self.back_stack:
            print("No Previous Place")
            return

        self.forward_stack.append(self.current)
        self.current = self.back_stack.pop()
        print("Current:", self.current)

    def forward(self):
        if not self.forward_stack:
            print("No Forward Place")
            return

        self.back_stack.append(self.current)
        self.current = self.forward_stack.pop()
        print("Current:", self.current)


gps = GPS()

gps.visit("Home")
gps.visit("Park")
gps.visit("Mall")

gps.back()
gps.back()

gps.forward()

gps.visit("Office")

gps.forward()