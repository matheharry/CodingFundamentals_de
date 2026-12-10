### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @explicitHints 1


# Bambus-Rand

## Schritt 1
Es gibt einen Startcode, den wir für dich vorbereitet haben. Versuche, ihn zuerst auszuführen. Das Ziel ist, Bambus entlang der **4** Seiten des Panda-Grundstücks zu pflanzen.

```template
player.onChat("bamboo", function () {
    agent.setItem(BAMBOO, 64, 1)
    for (let index = 0; index < 16; index++) {
        agent.place(DOWN)
        agent.move(FORWARD, 1)
    }
    agent.turn(LEFT_TURN)
})
```
