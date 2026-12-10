### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true
### @explicitHints 1


# Mach die Gegend schön!

## Schritt 1
Du musst **14 Löwenzahn** entlang der **4** Seiten des Verstecks pflanzen. Der Agent kann **14** Löwenzahn auf einer Seite pflanzen.

#### ~ tutorialhint 
Vergiss nicht, eine Anzahl für den Befehl ``||agent:Agent, setze Block||`` auszuwählen.


```ghost
player.onChat("flower", function () {
    for (let index = 0; index < 4; index++) {
        for (let index = 0; index < 14; index++) {
            agent.setItem(YELLOW_FLOWER, 64, 1)
            agent.place(DOWN)
            agent.move(FORWARD, 1)
        }
        agent.turn(RIGHT_TURN)
    }
})

```
