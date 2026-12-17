### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @explicitHints 1


# Lavaschwimmen

## Schritt 1
Deine Aufgabe ist es, mit ``||player:schwimmen||`` durch den Lavasee zu schwimmen. Versuche, ``||mobs:Feuerresistenz anwenden||`` auf den **nächsten Spieler** anzuwenden.



```ghost
player.onTravelled(SWIM_LAVA, function () {
    mobs.applyEffect(FIRE_RESISTANCE, mobs.target(NEAREST_PLAYER), 10, 1)
    mobs.clearEffect(mobs.target(NEAREST_PLAYER))
})
```
