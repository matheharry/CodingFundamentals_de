### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @explicitHints 1


# Entferne das Blattwerk!

## Schritt 1
Der Agent muss **8** Blöcke Blattwerk zerstören, während er **vorwärts** geht. Es gibt **16** Reihen Blattwerk, die der Agent zerstören muss. Der Agent muss ``||agent:Agent, zerstöre vorwärts||`` und ``||agent:Agent, bewege dich vorwärts||`` **8**-mal ausführen.
#### ~ tutorialhint 
```blocks
player.onChat("foliage", function () {
    for (let index = 0; index < 8; index++) {
        for (let index = 0; index < 8; index++) {
        	
        }
    }
})

```

```ghost
player.onChat("foliage", function () {
    for (let index = 0; index < 8; index++) {
        agent.destroy(FORWARD)
        agent.move(FORWARD, 1)
        for (let index = 0; index < 2; index++) {
            agent.move(FORWARD, 1)
            agent.turn(RIGHT_TURN)
        }
    }
})
```
