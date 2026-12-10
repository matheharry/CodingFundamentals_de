### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @explicitHints 1


# Bambus-Versteck

## Schritt 1
Programmiere den Agenten so, dass er auf jeder Seite der Sandfläche **3** Blöcke Bambus pflanzt. Füge einen Befehl ``||agent:Agent, dreh dich||`` hinzu, damit der Agent die Aufgabe abschließen kann.

#### ~ tutorialhint
Es sollten 2 **wiederhole**-Schleifen sein, eine in der anderen.
 
```ghost
player.onChat("bamboo", function () {
    for (let index = 0; index < 3; index++) {
        agent.setItem(BAMBOO, 64, 1)
        agent.place(DOWN)
        agent.move(FORWARD, 1)
    }
    agent.turn(RIGHT_TURN)
})
```
