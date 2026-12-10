### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @explicitHints 1


# Spirale

## Schritt 1
Solange der Agent den Block **vorn** prüft und der Block **nicht** der **Goldblock** ist, muss der Agent **vorwärts gehen**. Wenn der Agent **vorn** keinen Block **erkennt**, geht er auch **vorwärts**. Sonst **dreht** er sich **nach links**. Wenn der Agent den **Goldblock** erreicht, muss er ihn **zerstören** und **einsammeln**.

```ghost
player.onChat("3", function () {
    while (agent.inspect(AgentInspection.Block, FORWARD) != GOLD_BLOCK) {
        if (!(agent.detect(AgentDetection.Block, FORWARD))) {
            agent.move(FORWARD, 1)
        } else {
            agent.turn(LEFT_TURN)
        }
    }
    agent.destroy(FORWARD)
    agent.collectAll()
})
```
