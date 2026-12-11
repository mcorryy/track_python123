class BowlingGame:
    def __init__(self) -> None:
        self.rolls: list[int] = []

    def roll(self, pins: int) -> None:
        self.rolls.append(pins)

    def score(self) -> int:
        total_score = 0
        roll_index = 0

        for _ in range(10):
            if roll_index >= len(self.rolls):
                break

            if self.rolls[roll_index] == 10:  # Strike
                total_score += 10 + self.rolls[roll_index + 1] + self.rolls[roll_index + 2]
                roll_index += 1
            elif self.rolls[roll_index] + self.rolls[roll_index + 1] == 10:  # Spare
                total_score += 10 + self.rolls[roll_index + 2]
                roll_index += 2
            else:
                total_score += self.rolls[roll_index] + self.rolls[roll_index + 1]
                roll_index += 2

        return total_score
