### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @flyoutOnly 1
### @explicitHints 1


# Programmiere den Agenten so, dass er den ganzen Müll einsammelt!

## Schritt 1
Räume die Schildkrötenspuren mit den Blöcken ``||agent:Agent, zerstöre||`` und ``||agent:Agent, sammle alles ein||`` auf. Versuche einen ``||Schleifen:wiederhole||``-Block zu verwenden, damit der Code effizienter wird. Wenn du fertig bist, drücke die **Play**-Taste, um den Code zu kompilieren. Vergiss nicht, deinen Code in Minecraft auszuführen.


```ghost
player.onChat("garbage", function () {
    for (let index = 0; index < 4; index++) {
        agent.turn(LEFT_TURN)
        agent.move(FORWARD, 1)
        agent.destroy(FORWARD)
        agent.collectAll()
    }
})
```
