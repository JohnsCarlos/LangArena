from langarena.agents.echo import EchoAgent
from langarena.arena import Arena
from langarena.utils.visualize import print_log

agents = [EchoAgent("Alpha"), EchoAgent("Beta")]
arena = Arena(agents)

log = arena.debate("What is the future of AI?", rounds=3)
print_log(log)