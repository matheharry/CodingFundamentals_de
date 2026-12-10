### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true
### @explicitHints 1


# Gemeinsame Aufgabe

## Schritt 1
Wähle die Blöcke aus, die du brauchst, um den Tieren das richtige Zuhause zu bauen. Du findest hier alle Blöcke, die wir in den Lektionen verwendet haben, zum Ausprobieren!


```ghost
player.onChat("run", function () {
    agent.teleportToPlayer()
    agent.turn(LEFT_TURN)
    agent.move(FORWARD, 1)
    while (!(agent.detect(AgentDetection.Block, FORWARD))) {
    	
    }
    agent.place(FORWARD)
    agent.destroy(FORWARD)
    agent.setItem(GRASS, 1, 1)
    for (let index = 0; index < 4; index++) {
    	
    }
})

```
