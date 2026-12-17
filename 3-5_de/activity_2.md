### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration true 
### @explicitHints 1


# Baue ein Rathaus!

## Schritt 1
Wir haben eine Funktion **plantSeed** für dich erstellt. Sie ist einfach der Code aus der vorherigen Aktivität. Ziehe jetzt einen Befehl ``||player:bei Chat||`` in den Arbeitsbereich und nenne ihn **run**. Füge eine ``||loops:wiederhole||``-Schleife hinzu, klicke auf den Bereich **Erweitert**, dann auf **Funktionen**, und ziehe die Funktion ``||function:rufe plantSeed auf||`` in deine Schleife. Zähle, wie oft der Agent die Funktion **plantSeed** wiederholen muss. 

### ~ tutorialHint
Funktionen findest du im Bereich **Erweitert**. Es ist auch gut, Notizen zum Code zu hinterlassen, so wie wir es für dich bei den Funktionen getan haben. 

```template
/**
 * A function allows you to easily reuse code.
 */
function plantSeed () {
    agent.till(FORWARD)
    agent.move(FORWARD, 1)
    agent.place(DOWN)
}
```

```ghost
player.onChat("plantSection", function () {
    for (let index = 0; index < 11; index++) {
        plantSeed()
    }
    agent.move(FORWARD, 1)
})
```
