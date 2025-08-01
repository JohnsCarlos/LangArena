from .base import BaseAgent

class EchoAgent(BaseAgent):
    def respond(self, prompt):
        return f"{self.name} echoes: {prompt}"