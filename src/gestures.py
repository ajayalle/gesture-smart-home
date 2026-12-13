"""Hardware-independent gesture state machine reconstructed from the report."""
COMMANDS = {5: "1", 0: "0", 1: "2", 2: "3", 3: "4", 4: "5"}

class GestureController:
    def __init__(self):
        self.hold_start = None
        self.active_until = None
        self.last_command = None

    @property
    def active(self):
        return self.active_until is not None

    def update(self, fingers, now):
        if self.active and now >= self.active_until:
            self.active_until = None
            self.hold_start = None
            self.last_command = None
        if not self.active:
            if fingers != 5:
                self.hold_start = None
            elif self.hold_start is None:
                self.hold_start = now
            elif now - self.hold_start > 2:
                self.active_until = now + 10
                self.hold_start = None
                self.last_command = None
        if self.active:
            command = COMMANDS.get(fingers)
            if command is None:
                self.last_command = None
            elif command != self.last_command:
                self.last_command = command
                return command
        return None

def count_fingers(landmarks):
    points = landmarks.landmark
    fingers = [int(points[4].x < points[3].x)]
    fingers.extend(int(points[t].y < points[t - 2].y) for t in (8, 12, 16, 20))
    return sum(fingers), fingers
