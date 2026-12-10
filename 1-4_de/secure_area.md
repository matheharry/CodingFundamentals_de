### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @explicitHints 1


# Sichere das Gebiet

## Schritt 1
Programmiere den Agenten so, dass er einen **Eichenzaun** baut. Der Agent muss **Eichenzaun**-Blöcke nach rechts setzen, Hindernisse zerstören und vorwärts gehen. Der Zaun soll **17 Blöcke** lang sein.

#### ~ tutorialhint
Achte darauf, dass der Agent die Blöcke rechts setzt und die Blöcke links zerstört.

```blocks
player.onChat("fence", function () {
    agent.setItem(OAK_FENCE, 64, 1)
    for (let index = 0; index < 17; index++) {
            }
})
```
```ghost
player.onChat("fence", function () {
    agent.setItem(OAK_FENCE, 64, 1)
    for (let index = 0; index < 17; index++) {
        agent.place(RIGHT)
        agent.destroy(FORWARD)
        agent.move(FORWARD, 1)
    }
})
```
