### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @explicitHints 1


# Verscheuchen

## Schritt 1
Der Agent muss **Stolperdraht** setzen, damit die Wölfe nicht hineinkommen. Stelle ``||agent:Agent, setze Block||`` auf **Stolperdraht** und die Anzahl auf **64**. Verwende den ``||Schleifen:solange||``-Block und lege eine Bedingung hinein.

#### ~ tutorialhint
Denke daran, in deiner Bedingung **nicht** zu verwenden.

```blocks
player.onChat("hazing", function () {
    agent.setItem(TRIPWIRE, 64, 1)
    while (!(agent.detect(AgentDetection.Block, FORWARD))) {
    	
    }
})

```
```ghost
player.onChat("hazing", function () {
    agent.setItem(TRIPWIRE, 64, 1)
    while (!(agent.detect(AgentDetection.Block, FORWARD))) {
        agent.place(DOWN)
        agent.move(FORWARD, 1)
    }
})
```
