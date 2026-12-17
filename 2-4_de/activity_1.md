### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @explicitHints 1


# Umgebung

## Schritt 1
Solange der Agent den Block **unter** sich **prüft** und er **Packeis** ist, gilt: Wenn der Agent **rechts einen Block erkennt**, muss er sich **vorwärts bewegen**. Sonst muss er sich **nach rechts bewegen**.



```ghost
player.onChat("1", function () {
    while (agent.inspect(AgentInspection.Block, DOWN) == PACKED_ICE) {
        if (agent.detect(AgentDetection.Block, RIGHT)) {
            agent.move(FORWARD, 1)
        } else {
            agent.move(RIGHT, 1)
        }
    }
})
```

