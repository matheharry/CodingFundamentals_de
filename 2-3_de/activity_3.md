### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @explicitHints 1


# Spüre den Rover auf

## Schritt 1
Repariere diesen Code-Schnipsel. Das Ziel ist: Solange der Agent **nach vorn prüft** und dort **keinen Quarzblock** findet, muss er sich **vorwärts bewegen**. Wenn er **unter** sich einen **Goldblock erkennt**, muss er sich **nach rechts drehen**. Wenn er **unter** sich einen **Eisenblock erkennt**, muss er sich **nach links drehen**. Am Ende soll der Agent „Found the rover!“ sagen.




```template
player.onChat("rover", function () {
    while (agent.inspect(AgentInspection.Block, FORWARD) != BLOCK_OF_QUARTZ) {
            if (agent.inspect(AgentInspection.Block, UP) == GOLD_BLOCK) {
            agent.turn(LEFT_TURN)
        }
            if (agent.inspect(AgentInspection.Block, RIGHT) == IRON_BLOCK) {
            agent.turn(RIGHT_TURN)
        }
        agent.move(FORWARD, 1)
    }
    player.say("Found the rover!")
})
```

