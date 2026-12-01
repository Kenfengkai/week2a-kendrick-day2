# AT THE END OF LESSON, COPY YOUR CODE FROM MINECRAFT HERE.
# THIS IS SO THAT YOU HAVE A RECORD OF YOUR CODE FROM MINECRAFT CODE BUILDER

player.on_chat("chop", on_chat8)

def on_chat9(down):
    
    for i in range(down):
       agent.destroy(DOWN) 
       agent.destroy(FORWARD)
       agent.destroy(UP)
       agent.destroy(LEFT)
       agent.destroy(RIGHT)
       agent.move(FORWARD, 1)
player.on_chat("mine", on_chat9)











def on_chat10(length):
    for i in range(length):
        agent.place(FORWARD)
        agent.move(RIGHT, 1)


player.on_chat("build", on_chat10)
