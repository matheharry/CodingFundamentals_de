### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @explicitHints 1


# Eisen

## Schritt 1
Solange der Agent den Block **unter** sich prüft und der Block **kein Eisenerz** ist, muss der Agent **vorwärts gehen**. Wenn der Agent **vorn** einen Block **erkennt**, muss er **nach vorn zerstören**. Wenn der Agent Eisen findet, programmiere ihn so, dass er es **einsammelt**. Beachte: Um einen Block einzusammeln, muss der Agent ihn zuerst zerstören.

```ghost
player.onChat("4", function () {
    while (agent.inspect(AgentInspection.Block, DOWN) != IRON_ORE) {
        if (agent.detect(AgentDetection.Block, FORWARD)) {
            agent.destroy(FORWARD)
        }
        agent.move(FORWARD, 1)
    }
    player.say("Found the iron ore!")
    agent.destroy(DOWN)
    agent.collectAll()
})
```
