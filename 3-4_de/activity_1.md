### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @explicitHints 1


# Baue die Rohstoffe ab!

## Schritt 1
Der Agent muss **Golderz**- und **Eisenerz**-Blöcke abbauen. Erstelle mehrere ``||player:bei Chat||``-Befehle, mit denen du den Agenten in verschiedene Richtungen steuerst, zum Beispiel **forward**, **back** und **right**. Statt festzulegen, wie weit der Agent gehen soll, kannst du Variablen verwenden. Wenn du den Befehl im Chat eingibst, schreibe **forward** und **eine Zahl**, zum Beispiel **forward 5**, wenn der Agent sich **5 Schritte vorwärts bewegen** soll. So kannst du jederzeit ändern, wie viele Schritte der Agent geht, ohne den Code zu ändern. 

### ~ tutorialHint
Vergiss nicht, die Blöcke ``||agent:Agent, zerstöre||`` und ``||agent:Agent, sammle alles ein||`` hinzuzufügen, damit der Agent die Mineralien abbaut. 

```template
player.onChat("forward", function (num1) {
    agent.move(FORWARD, num1)
})
```
```ghost
player.onChat("right", function (num1) {
    agent.turn(RIGHT_TURN)
    agent.move(FORWARD, num1)
})
player.onChat("back", function (num1) {
    agent.turn(RIGHT_TURN)
    agent.turn(RIGHT_TURN)
    agent.move(FORWARD, num1)
})
player.onChat("left", function (num1) {
    agent.turn(LEFT_TURN)
    agent.move(FORWARD, num1)
})
player.onChat("collect", function () {
    agent.destroy(DOWN)
    agent.collectAll()
})
```


