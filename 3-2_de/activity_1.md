### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @explicitHints 1


# Am Dinosaurier vorbei!

## Schritt 1
Du musst an dem Dinosaurier vorbeischleichen und dich dafür ``||mobs:unsichtbar machen||``. Schaffst du das? 


### ~ tutorialHint
Drücke in Minecraft Umschalt und W, um zu schleichen. 


```ghost
player.onTravelled(SNEAK, function () {
    mobs.applyEffect(INVISIBILITY, mobs.target(NEAREST_PLAYER), 3, 1)
})
```
