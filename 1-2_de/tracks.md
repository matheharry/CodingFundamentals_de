### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @flyoutOnly 1
### @explicitHints 1


# Programmiere den Agenten so, dass er den Schildkrötenspuren folgt!

## Schritt 1
Bewege den Agenten mit einem ``||agent:Agent, bewege dich vorwärts||``-Block entlang der Schildkrötenspuren bis zu den Toren. Wenn du fertig bist, drücke die **Play**-Taste, um den Code zu kompilieren. Vergiss nicht, deinen Code in Minecraft auszuführen.

```ghost
player.onChat("tracks", function () {
    agent.move(FORWARD, 1)
    agent.turn(LEFT_TURN)
})
for (let index = 0; index < 4; index++) {
    	
 }
```
