### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @explicitHints 1


# Die Umgebung

## Schritt 1
Solange der Agent den Block **unter** sich prüft und der Block **Stein** ist, muss der Agent **vorwärts gehen**. Wenn der Agent **vorn** keinen Block **erkennt**, geht er **vorwärts**. Sonst **dreht** er sich **nach links**.

```template
player.onChat("inspect", function () {
    while (agent.inspect(AgentInspection.Block, DOWN) == STONE) {
        
    }
})
```

```ghost
player.onChat("inspect", function () {
    while (agent.inspect(AgentInspection.Block, DOWN) == STONE) {
        if (!(agent.detect(AgentDetection.Block, FORWARD))) {
            agent.move(FORWARD, 1)
        } else {
            agent.turn(LEFT_TURN)
        }
    }
})
```
