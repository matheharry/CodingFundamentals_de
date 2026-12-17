### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @explicitHints 1


# Bauen

## Schritt 1
Gib dir selbst mit ``||mobs:gib||`` mindestens **34 Smaragdblöcke**. Erstelle eine neue ``||variable||`` und nenne sie **count**. Hol dir einen ``||blocks:bei Block platziert||``-Block und stelle ihn auf **Smaragd**. Ziehe den ``||ändere count||``-Block in den ``||blocks:bei Block platziert||``-Block und füge einen ``||player:sag||``-Block hinzu. Füge ``||count||`` in den ``||player:sag||``-Block ein. So zählt das Spiel jedes Mal mit, wenn du einen Block setzt. 

### ~ tutorialhint 

Du kannst Eisen, Gold, Smaragd oder Diamant auswählen. 

```blocks
let count = 0
blocks.onBlockPlaced(EMERALD_BLOCK, function () {
    count += 1
    player.say(count)
})

```

```ghost
blocks.onBlockBroken(STONE, function () {
    count += 1
    player.say(count)
})
let count = 0
mobs.give(
mobs.target(NEAREST_PLAYER),
STONE,
1
)
})
```


