### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @explicitHints 1


# Raum in 3D

## Schritt 1
Programmiere den Agenten so, dass er zum **Goldblock** kommt und ihn einsammelt. Der Agent macht das zuerst auf dem Boden. Danach **geht er 3 Ebenen nach oben** und wiederholt den Ablauf.

```template
player.onChat("3D", function () {
    for (let index = 0; index < 2; index++) {
        
    }
})
``` 
```ghost
player.onChat("3D", function () {
    for (let index = 0; index < 2; index++) {
        while (agent.inspect(AgentInspection.Block, FORWARD) != GOLD_BLOCK) {
            if (!(agent.detect(AgentDetection.Block, FORWARD))) {
                agent.move(FORWARD, 1)
            } else {
                agent.turn(LEFT_TURN)
            }
        }
        agent.destroy(FORWARD)
        agent.collectAll()
        agent.move(UP, 3)
    }
})
```
