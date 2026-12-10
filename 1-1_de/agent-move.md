### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @flyoutOnly 1
### @explicitHints 1


# Programmiere den Agenten so, dass er zur Goldplatte läuft!

## Schritt 1
Wähle einen ``||player:bei Chat||``-Befehl und benenne ihn von **run** in **1** um.
Wähle einen ``||agent:Agent, bewege dich vorwärts||``-Block und ziehe ihn in den ``||player:bei Chat||``-Befehl. Ändere die **Anzahl** der Schritte, die der Agent geht, auf **3**, damit der Agent die Goldplatte erreicht. Wenn du fertig bist, drücke die **Play**-Taste, um den Code zu kompilieren, gehe dann zu Minecraft, drücke **t** und tippe **1** ein.

#### ~ tutorialhint
Du kannst die Anzahl der Schritte, die dein Agent geht, ändern, indem du die Zahl im Block ``||agent:Agent, bewege dich||`` änderst. Du kannst auch einen ``||agent:Agent, dreh dich||``-Block verwenden, um den Agenten nach links oder rechts zu drehen.



```ghost
player.onChat("1", function () {
    agent.move(FORWARD, 1)
    agent.turn(LEFT_TURN)
})

```
