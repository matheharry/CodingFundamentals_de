### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @flyoutOnly 1
### @explicitHints 1


# Programmiere den Agenten so, dass er nach oben zur Goldplatte kommt!

## Schritt 1
Programmiere den Agenten so, dass er die Goldplatte erreicht. Du musst auf deiner Goldplatte bleiben, während der Agent auf der anderen bleiben muss.
Wenn du fertig bist, drücke die **Play**-Taste, um den Code zu kompilieren. Gehe zu Minecraft, um deinen Code auszuführen.


```ghost
player.onChat("last", function () {
    agent.move(FORWARD, 1)
    agent.turn(LEFT_TURN)
})
```
