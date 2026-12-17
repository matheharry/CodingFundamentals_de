### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @explicitHints 1


# Tiefer Stein

## Schritt 1
Repariere diesen Code-Schnipsel. Das Ziel für den Agenten ist: Er soll sich nach unten in die Oberfläche graben, bis er auf einen **Goldblock** auf der **linken** Seite trifft. Auf dem Weg nach unten erkennt der Agent, ob **Stein** vor ihm ist, und sammelt ihn ein.

```template
player.onChat("dig", function () {
    while (agent.inspect(AgentInspection.Block, LEFT) == AIR) {
        agent.destroy(DOWN)
        agent.move(DOWN, 1)
            if (agent.inspect(AgentInspection.Block, FORWARD) != GRASS) {
                player.say("Found the stone!")
                agent.destroy(FORWARD)
                agent.collectAll()
        }
    }
})
```


