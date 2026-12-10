### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @explicitHints 1


# Finde das Junge!

## Schritt 1
Programmiere den Agenten so, dass er einen Weg gräbt, ohne zu wissen, wie weit er geht – mit ``||Schleifen:solange||`` und ``||agent:Agent, erkenne||``. Der Agent muss ``||agent:Agent, zerstöre vorwärts||`` und ``||agent:Agent, zerstöre nach oben||``, damit du durch den ganzen Schnee gehen kannst! Wenn du fertig bist, drücke die **Play**-Taste, um den Code zu kompilieren. Vergiss nicht, deinen Code in Minecraft auszuführen.

#### ~ tutorialhint 
Achte auf die Formen der Code-Schnipsel, wenn du sie zusammensteckst. Verwende ``||agent:Agent, bewege dich vorwärts||``.

```template
player.onChat("cub", function () {
    while (agent.detect(AgentDetection.Block, FORWARD)) {
    	
    }
})
```

```ghost
player.onChat("cub", function () {
    while (agent.detect(AgentDetection.Block, FORWARD)) {
        agent.destroy(FORWARD)
        agent.move(FORWARD, 1)
        agent.destroy(UP)
    }
})

```
