### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @explicitHints 1


# Umgebung

## Schritt 1
Solange der Agent **unter** sich einen Block **erkennt**, muss er vorwärts gehen. Wenn der Agent den Block **unter** sich **prüft** und **Luft** findet, nutze den ``||player:sag||``-Befehl, um **Krater gefunden!** zu sagen.



```template
player.onChat("crater", function () {
            player.say("Crater found!")
})
```
```ghost
player.onChat("1", function () {
    while (agent.detect(AgentDetection.Block, DOWN)) {
        agent.move(FORWARD, 1)
    }
    if (agent.inspect(AgentInspection.Block, DOWN) == AIR) {
        player.say("Crater found!")
    }
})
```