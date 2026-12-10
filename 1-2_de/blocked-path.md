### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @flyoutOnly 1
### @explicitHints 1


# Programmiere den Agenten so, dass er den Schildkrötenspuren folgt und Hindernisse zerstört!

## Schritt 1
Lass den Agenten den **Baumstamm zerstören**, der im Weg ist, und zwar mit den Blöcken ``||agent:Agent, zerstöre||`` und ``||agent:Agent, sammle alles ein||``. Versuche einen ``||Schleifen:wiederhole||``-Block zu verwenden, damit der Code effizienter wird. Wenn du fertig bist, drücke die **Play**-Taste, um den Code zu kompilieren. Vergiss nicht, deinen Code in Minecraft auszuführen.


```ghost
player.onChat("path", function () {
    for (let index = 0; index < 4; index++) {
        agent.turn(LEFT_TURN)
        agent.move(FORWARD, 1)
        agent.destroy(FORWARD)
        agent.collectAll()
    }
})
```
