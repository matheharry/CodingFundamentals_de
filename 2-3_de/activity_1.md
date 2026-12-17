### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @explicitHints 1


# Finde den Stein

## Schritt 1
Repariere diesen Code-Schnipsel. Der Agent muss Folgendes tun: sich **4-mal nach links bewegen**, **nach unten zerstören** und sich **nach unten bewegen**. Wenn der Agent **vorn** einen **Steinblock erkennt**, soll er „Found the stone!“ sagen, **nach vorn zerstören** und **alles einsammeln**. Wenn er den Stein **nicht erkennt**, soll der Agent „No stone here!“ sagen. Nach jeder Bewegung nach unten muss der Agent sich **1 Block nach oben** zur Oberfläche bewegen. Diese Aktivität muss **4-mal** wiederholt werden.





```template
player.onChat("stone", function () {
    for (let index = 0; index < 3; index++) {
        agent.move(RIGHT, 4)
        agent.destroy(DOWN)
        agent.move(DOWN, 1)
        if (agent.inspect(AgentInspection.Block, FORWARD) != STONE) {
            player.say("Found the stone!")
            agent.destroy(FORWARD)
            agent.collectAll()
        } else {
            player.say("No stone here!")
        }
        agent.move(UP, 1)
    }
})
```
