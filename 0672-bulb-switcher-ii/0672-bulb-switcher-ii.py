class Solution:
    def press1(self, bulb):
        return [1 - x for x in bulb]

    def press2(self, bulb):
        flipped = bulb[:]
        for i in range(1, len(bulb), 2):
            flipped[i] = 1 - flipped[i]
        return flipped

    def press3(self, bulb):
        flipped = bulb[:]
        for i in range(0, len(bulb), 2):
            flipped[i] = 1 - flipped[i]
        return flipped

    def press4(self, bulb):
        flipped = bulb[:]
        for i in range(0, len(bulb), 3):
            flipped[i] = 1 - flipped[i]
        return flipped

    def combinations(self, n, presses):
        bulbs = [1] * min(n, 6)

        states = {tuple(bulbs)}

        for _ in range(presses):
            new_states = set()

            for state in states:
                bulb = list(state)

                new_states.add(tuple(self.press1(bulb)))
                new_states.add(tuple(self.press2(bulb)))
                new_states.add(tuple(self.press3(bulb)))
                new_states.add(tuple(self.press4(bulb)))

            states = new_states

        return len(states)

    def flipLights(self, n: int, presses: int) -> int:
        return self.combinations(n, presses)
