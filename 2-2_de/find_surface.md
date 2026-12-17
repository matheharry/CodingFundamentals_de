### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @explicitHints 1


# Erreiche Magma

## Schritt 1
Programmiere den Agenten so, dass er sich **vorwärts bewegt**. Solange der Agent den Block **unter** sich **prüft** und er **kein Magma** ist, muss der Agent sich **nach unten bewegen**.


```ghost
player.onChat("magma", function () {
    agent.move(FORWARD, 1)
    while (agent.inspect(AgentInspection.Block, DOWN) != MAGMA_BLOCK) {
        agent.move(DOWN, 1)
    }
})
```

