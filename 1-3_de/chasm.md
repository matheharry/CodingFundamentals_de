### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @explicitHints 1


# Die große Schlucht!

## Schritt 1
Programmiere den Agenten so, dass er eine **Brücke** über die Schlucht im Eis baut. Mit ``||agent:Agent, setze Block oder Gegenstand||`` sorgst du dafür, dass der Agent die nötigen Materialien im Inventar hat. Wähle **Eiche** als Baumaterial und **64** als **Anzahl der Blöcke**. ``||Schleifen:solange||`` der Agent **keine** Blöcke nach unten erkennt, soll er die Eichenbretter **nach unten** setzen und **vorwärts** gehen, um eine Brücke zu bauen.


```template
player.onChat("chasm", function () {
    agent.setItem(PLANKS_OAK, 1, 1)
    agent.move(FORWARD, 1)
    while (!(agent.detect(AgentDetection.Block, DOWN))) {
    	
    }
})
```

```ghost
player.onChat("chasm", function () {
    agent.setItem(PLANKS_OAK, 64, 1)
    agent.move(FORWARD, 1)
    while (!(agent.detect(AgentDetection.Block, FORWARD))) {
        agent.place(DOWN)
        agent.move(FORWARD, 1)
    }
})

```
