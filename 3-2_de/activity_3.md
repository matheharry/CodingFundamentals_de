### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @explicitHints 1


# Versorge das Portal mit Strom!

## Schritt 1
Du musst einen Blitz einschlagen lassen, während du auf den **Goldplatten** stehst. Stelle zuerst mit ``||loops:beim Start||`` das ``||gameplay:Wetter||`` auf Regen. Setze dann ``||logic:wenn||``, ``||blocks:prüfe auf||`` und ``||mobs:Blitz erzeugen||`` in ``||player:bei Bewegung||``, damit der Blitz genau im richtigen Moment einschlägt. 

### ~ tutorialHint
Die Goldplatten liegen unter dir bei den Koordinaten **0, -1, 0**. 

```ghost
player.onTravelled(WALK, function () {
    if (blocks.testForBlock(GOLD_BLOCK, pos(0, -1, 0))) {
        mobs.spawn(LIGHTNING_BOLT, pos(0, 0, 0))
    }
})
gameplay.setWeather(RAIN)
```
