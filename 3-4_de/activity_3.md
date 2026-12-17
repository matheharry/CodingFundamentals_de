### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @explicitHints 1


# Baue ein Rathaus!

## Schritt 1
Nutze **Stein** als Baumaterial, erstelle **3** ``||variable:Variablen||`` und nenne sie **width**, **length** und **height**. Stelle die ``||variable:Variablen||`` auf die richtigen Werte. Vergiss nicht, deine Variablen dem Befehl ``||player:bei Chat||`` hinzuzufügen.

```ghost
player.onChat("town_hall", function (length, width, height) {
    for (let index = 0; index < height; index++) {
        for (let index = 0; index < 2; index++) {
            for (let index = 0; index < length; index++) {
                agent.setItem(STONE, 1, 1)
                agent.place(DOWN)
                agent.move(FORWARD, 1)
            }
            agent.turn(RIGHT_TURN)
            for (let index = 0; index < width; index++) {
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
