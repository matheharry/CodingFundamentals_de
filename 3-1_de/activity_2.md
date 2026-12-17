### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @explicitHints 1


# Der Aufstieg

## Schritt 1
Deine Aufgabe ist es, mit ``||mobs:hoch springen||`` sehr hoch zu springen, um in den unerreichbaren Bereich zu klettern. 


```ghost
loops.forever(function () {
    mobs.applyEffect(JUMP_BOOST, mobs.target(NEAREST_PLAYER), 10, 1)
    mobs.clearEffect(mobs.target(NEAREST_PLAYER))
})
```
