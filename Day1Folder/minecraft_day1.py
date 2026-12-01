# AT THE END OF LESSON, COPY YOUR CODE FROM MINECRAFT HERE.
# THIS IS SO THAT YOU HAVE A RECORD OF YOUR CODE FROM MINECRAFT CODE BUILDER
################# Function Section #############################
def on_chat():
    agent.teleport_to_player()
player.on_chat("tp", on_chat)

def on_chat2():
    agent.turn(LEFT)
player.on_chat("turnleft", on_chat2)


def on_chat3():
    agent.turn_right()
player.on_chat("turnright", on_chat3)

def on_chat4(steps):
    agent.move(FORWARD, steps)
player.on_chat("run", on_chat4)

def on_chat5(fly):
    agent.move(UP, fly)
player.on_chat("up", on_chat5)

def on_chat6(FALL):
    agent.move(DOWN, FALL)
player.on_chat("drop", on_chat6)

def on_chat7():
    agent.move(FORWARD, 4)
    agent.turn_left()
    agent.move(FORWARD, 4)
    agent.turn_right()
    agent.move(FORWARD, 3)
    for i in range(3):
        agent.move(UP, 1)
        agent.move(FORWARD, 1)
    for i in range(4):
        agent.move(FORWARD, 1)
        agent.move(DOWN, 1)
player.on_chat("clear", on_chat7)


################## On Chat Commands Section #####################
