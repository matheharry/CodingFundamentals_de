### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @explicitHints 1


# Vieh

## Schritt 1
Schau dir den Startcode an und versuche, ihn auszuführen. Dieser Code erlaubt es dir, den Agenten zu steuern, ohne Blöcke zu zählen. Schau dir den Weg an, den der Agent nehmen muss, und beende die Codesequenz mit den richtigen Drehungen für den Agenten. Achte darauf, dass der Agent die **Goldplatte** erreicht.

```template
player.onChat("sheep", function () {
    while (!(agent.detect(AgentDetection.Block, FORWARD))) {
        agent.move(FORWARD, 1)
    }
    agent.turn(LEFT_TURN)
})

```
