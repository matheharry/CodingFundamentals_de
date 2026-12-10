### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @explicitHints 1


# Getrennte Familie!

## Schritt 1
Programmiere den Agenten so, dass er eine Brücke über die Schlucht im Eis baut. Sorge dafür, dass der Agent **64** Blöcke **Eichenbretter** im Inventar hat.

#### ~ tutorialhint 
Vergiss nicht, in deiner **solange**-Schleife **nicht** zu verwenden. Überlege, wo der Agent die Blöcke setzen soll.


```ghost
player.onChat("family", function () {
    agent.setItem(PLANKS_OAK, 64, 1)
    agent.move(FORWARD, 1)
    while (!(agent.detect(AgentDetection.Block, FORWARD))) {
        agent.place(DOWN)
        agent.move(FORWARD, 1)
        agent.turn(LEFT_TURN)
    }
})

```
