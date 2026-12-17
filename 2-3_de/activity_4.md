### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @explicitHints 1


# Repariere den Rover

## Schritt 1
Repariere diesen Code-Schnipsel. Das Ziel ist: Solange der Agent einen Block **prüft** und dort **keine Luft** findet, muss er sich **nach rechts bewegen**. Wenn der Agent **vorn** den Block **Lapislazuli** findet, muss er sich **nach rechts bewegen**, **nach links drehen** und dann **nach rechts bewegen**. Danach soll der Agent „Found the break!“ sagen und **vorn einen Redstoneblock platzieren**.



```template
player.onChat("repair", function () {
    while (agent.inspect(AgentInspection.Block, FORWARD) == AIR) {
        agent.move(RIGHT, 1)
        if (agent.inspect(AgentInspection.Block, FORWARD) == LAPIS_LAZULI_BLOCK) {
            agent.move(RIGHT, 1)
            agent.turn(RIGHT_TURN)
            agent.move(LEFT, 1)
        }
    }
    player.say("Found the break!")
    agent.setItem(GRASS, 1, 1)
    agent.place(FORWARD)
})
```
