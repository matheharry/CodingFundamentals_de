### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @explicitHints 1


# Lass es regnen!

## Schritt 1
Lass es regnen, während du in Minecraft tanzt! Dafür brauchst du mehrere Ereignisse. 1. Erstelle deine Variablen, zum Beispiel **walk**, **jump** und/oder **break**. 2. Wähle die Ereignisse aus, zum Beispiel ``||player:bei Fall||`` und ``||player:bei Bewegung||``. 3. Setze deine neuen ``||variables||`` in jedem passenden Ereignisblock auf ``||logic:wahr||``. 4. Nutze einen ``||loop:für immer||``-Block und ziehe eine ``||logic:wenn||``-Abfrage hinein. Setze deine Bedingungen auf ``||logic:wahr||`` und füge einen ``||gameplay:Wetter||``-Block hinzu, der auf **Regen** gestellt ist. 

### ~ tutorialHint
```blocks
let walk = false
player.onTravelled(WALK, function () {
    walk = true
})
loops.forever(function () {
    if (walk == true && "" == "") {
    	
    }
})

```

```ghost
let climb = false
let walk = false
let _break = false
player.onTravelled(CLIMB, function () {
    climb = true
})
player.onTravelled(WALK, function () {
    walk = true
})
blocks.onBlockBroken(STONE, function () {
    _break = true
})
loops.forever(function () {
    if (walk == true && climb == (true && _break == true)) {
        gameplay.setWeather(RAIN)
    }
})
```
