### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @flyoutOnly 1
### @explicitHints 1


# Programmiere den Agenten so, dass er nach oben zur Goldplatte kommt!

## Schritt 1
Nutze ``||player:bei Chat||``- und ``||agent:Agent, bewege dich||``-Befehle, um den Agenten zur Goldplatte zu programmieren.
Du kannst den Agenten so programmieren, dass er sich **nach oben** bewegt. Wenn du fertig bist, drücke die **Play**-Taste, um den Code zu kompilieren. Gehe zu Minecraft, um deinen Code im Spiel auszuführen.



```ghost
player.onChat("up", function () {
    agent.move(FORWARD, 1)
    agent.turn(LEFT_TURN)
})

```
