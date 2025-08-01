class Arena:
    def __init__(self, agents):
        self.agents = agents

    def debate(self, topic, rounds=3):
        log = []
        prompt = topic
        for i in range(rounds):
            round_log = {"round": i + 1, "exchanges": []}
            for agent in self.agents:
                response = agent.respond(prompt)
                round_log["exchanges"].append({"agent": agent.name, "response": response})
                prompt = response
            log.append(round_log)
        return log