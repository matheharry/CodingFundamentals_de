### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @explicitHints 1


# Finde die Probe!

## Schritt 1
**Solange** der Agent den Block **unter** sich **prüft** und **kein blaues Eis** findet, programmierst du den Agenten so, dass er **zerstört** und sich **nach unten bewegt**. Wenn der Agent das **blaue Eis** findet, muss er **nach unten zerstören** und die Probe **einsammeln**.

```ghost 
player.onChat("ice", function () {
    while (agent.inspect(AgentInspection.Block, DOWN) != ICE) {
        agent.destroy(DOWN)
        agent.move(DOWN, 1)
    }
    agent.destroy(DOWN)
    agent.collectAll()
    
})
```

