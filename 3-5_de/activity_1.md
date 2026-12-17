### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @explicitHints 1


# Pflanze einen Samen!

## Schritt 1
Sprich zuerst mit dem Agenten, um sein Inventar zu öffnen, und gib ihm die Samen. Erstelle dann einen Befehl ``||player:bei Chat||`` und füge ``||agent:Agent, bearbeite vorwärts||`` und ``||agent:Agent, platziere vorwärts||`` hinzu. 

```ghost
player.onChat("plantSeed", function () {
    agent.till(FORWARD)
    agent.place(FORWARD)
})
```
