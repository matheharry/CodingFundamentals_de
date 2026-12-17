### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @explicitHints 1


# Umgebung

## Schritt 1
Solange der Agent den Block **unter** sich **prüft** und er **kein Packeis** ist, gilt: Wenn der Agent **rechts einen Block erkennt**, muss er sich **vorwärts bewegen**. Sonst muss er sich **nach rechts bewegen**. In derselben Schleife gilt: Wenn der Agent den Block **unter** sich **prüft** und er ist entweder **Bruchstein** **oder** **Kies**, muss er **nach unten zerstören** und **alles einsammeln**.



```template
player.onChat("ice", function () {
    while (0 == 0) {
        if (true) {
        	
        } else {
        	
        }
        if (agent.inspect(AgentInspection.Block, DOWN) == COBBLESTONE ||agent.inspect(AgentInspection.Block, DOWN) == GRAVEL ) {
        	
        }
    }
})
```
```ghost
player.onChat("2", function () {
    while (agent.inspect(AgentInspection.Block, DOWN) != PACKED_ICE) {
        if (agent.detect(AgentDetection.Block, RIGHT)) {
            agent.move(FORWARD, 1)
        } else {
            agent.move(RIGHT, 1)
        }
        if (agent.inspect(AgentInspection.Block, DOWN) == COBBLESTONE || agent.inspect(AgentInspection.Block, DOWN) == GRAVEL) {
            agent.destroy(DOWN)
            agent.collectAll()
        }
    }
})
```
