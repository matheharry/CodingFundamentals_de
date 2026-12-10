### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @explicitHints 1


# Hühnergehege

## Schritt 1
Der Agent muss **2** Schichten aus **9** Blöcken **Eisengitter** setzen. Es gibt **4** Seiten, die **Eisengitter** bekommen sollen. Vergiss nicht, ``||agent:Agent, bewege dich nach oben||`` zu verwenden, um die zweite Ebene zu bauen.

#### ~ tutorialhint
Am Ende hast du **3** ``||Schleifen:wiederhole||``-Befehle, die ineinander liegen. Achte darauf, dass der Agent mehr als 64 Blöcke im Inventar hat!

```ghost
player.onChat("chicken", function () {
    for (let index = 0; index < 2; index++) {
        agent.setItem(IRON_BARS, 1, 1)
        for (let index = 0; index < 4; index++) {
            for (let index = 0; index < 9; index++) {
                agent.place(DOWN)
                agent.move(FORWARD, 1)
            }
            agent.turn(RIGHT_TURN)
        }
        agent.move(UP, 1)
    }
})

```
