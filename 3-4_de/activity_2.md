### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @explicitHints 1


# Baue ein erstes Haus!

## Schritt 1
Nutze den vorgegebenen Beispielcode, um 1 Reihe Blöcke zu setzen. Dann muss der Agent das Gleiche **4-mal** wiederholen, sich danach ``||agent:Agent, bewege dich nach oben||`` bewegen und es erneut **wiederholen**. Nimm die Variable ``||variable:höhe||`` und füge sie in den ``||loops:wiederhole||``-Block ein. Mit diesem Code baust du **1** Haus. 


### ~ tutorialHint
Vergiss nicht, beim Eingeben des Befehls im Chat deine Zahlen anzugeben, zum Beispiel **house 2 5**. 

```template    
 player.onChat("house", function (height, size) {
    for (let index = 0; index < size; index++) {
        agent.setItem(STONE, 1, 1)
        agent.place(DOWN)
        agent.move(FORWARD, 1)
    }
    agent.turn(RIGHT_TURN)
})
```

```ghost
player.onChat("build-simple", function (size, height) {
    for (let index = 0; index < height; index++) {
        for (let index = 0; index < 4; index++) {
            for (let index = 0; index < size; index++) {
                agent.setItem(STONE, 1, 1)
                agent.place(DOWN)
                agent.move(FORWARD, 1)
            }
            agent.turn(RIGHT_TURN)
        }
        agent.move(UP, 1)
    }
})
```



