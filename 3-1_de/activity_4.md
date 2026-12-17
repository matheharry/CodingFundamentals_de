### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @explicitHints 1

# Veränder die Welt!

## Schritt 1
Nutze das Ereignis ``||player:bei Bewegung||``, um einen Block an den ``||positions:Welt||``-Koordinaten **100, 68, 100** zu setzen. Erstelle eine ``||variable||`` und nenne sie **count**. Ziehe den ``||ändere count um 1||``-Block und einen ``||blocks:platziere||``-Block mit der Variablen ``||count||`` dazu. So wird der Wert um 1 erhöht und ein Block gesetzt, der zu dieser Block-ID gehört: 1=Stein, 2=Gras, 3=Erde usw. Nutze ein anderes Ereignis, zum Beispiel ``||player:bei Fall||``, um den Block zurückzusetzen. Ziehe dazu ``||setze count||`` auf **0**, um die Zählung neu zu starten, und füge einen ``||blocks:platziere||``-Block mit der Variablen ``||variable:count||`` an denselben Weltkoordinaten hinzu. So wird der Block jedes Mal zurückgesetzt, wenn du in der Welt springst. 

### ~ tutorialhint 
Vergiss nicht, ``||positions:Welt||``-Positionen zu verwenden, um die Koordinaten anzugeben. 

```blocks
let count = 0
player.onTravelled(WALK, function () {
    count += 1
    blocks.place(count, world(100, 68, 100))
})
```


```ghost
let count = 0
player.onTravelled(WALK, function () {
    count += 1
    blocks.place(count, world(100, 68, 100))
})
player.onTravelled(FALL, function () {
    count = 0
    blocks.place(count, world(100, 68, 100))
})
```

