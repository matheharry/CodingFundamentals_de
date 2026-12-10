### @codeStart players set @s makecode 0
### @codeStop players set @s makecode 1

### @hideIteration false 
### @explicitHints 1


# Höher hinaus!

## Schritt 1
Programmiere den Agenten so, dass er einen Turm aus **Eichenholz** baut, der **10** Blöcke hoch ist. Sorge zuerst dafür, dass der Agent mit dem Befehl ``||agent:Agent, setze Block oder Gegenstand||`` **64** Blöcke **Eichenbretter** hat. Programmiere den Agenten, Eichenbretter **vorwärts**, **links** und **rechts** zu setzen – mit dem ``||agent:Agent, platziere||``-Block. Nach dem Setzen muss der Agent **nach oben** gehen.

#### ~ tutorialhint 
Versuche einen ``||Schleifen:wiederhole||``-Block und ändere die Zahl auf **10**.

## Schritt 2
Programmiere den Agenten so, dass er vom Turm **nach unten** geht und eine **Leiter** baut, die **10** Blöcke hoch ist. Du brauchst die Leiter, damit du hinaufklettern kannst!

#### ~ tutorialhint 
Vergiss nicht, mit ``||agent:Agent, setze Block||`` **64** Blöcke **Leiter** im Inventar des Agenten auszuwählen, damit er die Leiter setzen kann.


```ghost
player.onChat("tower", function () {
    agent.move(FORWARD, 1)
    agent.setItem(LADDER, 64, 1)
    for (let index = 0; index < 10; index++) {
        agent.place(FORWARD)
        agent.move(UP, 1)
    }
    agent.move(DOWN, 10)
})

```
