import random
import string

class Robot(object):

    names = set()

    def __init__(self):
        self.set_name()

    def reset(self):
        self.set_name()

    def set_name(self):
        while True:
            self.name = ''.join(
                random.choices(string.ascii_uppercase, k=2) + random.choices(string.digits, k=3)
            )
            if self.name not in Robot.names:
                Robot.names.add(self.name)
                break