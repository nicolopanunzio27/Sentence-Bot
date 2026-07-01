# Sentence Bot

Un semplice bot automatico in Python che invia messaggi casuali da una lista predefinita utilizzando automazione mouse e tastiera.

## Funzionalità

* Invio automatico di messaggi
* Selezione casuale delle frasi
* Evita ripetizioni finché tutte le frasi non vengono usate
* Configurazione del delay personalizzabile
* Salvataggio delle frasi già utilizzate
* Selezione automatica della posizione del click
* Comandi da terminale (`start`, `stop`, `quit`)

---

# Requisiti

## Python

Consigliato Python 3.9+

## Librerie necessarie

Installa le dipendenze con:

```bash
pip install pyautogui pyperclip pynput
```

---

# Struttura dei file

```text
project/
│
├── main.py
├── sentences.txt
├── config.txt
└── used_sentences.txt
```

---

# Configurazione

## 1. sentences.txt

Contiene i messaggi da inviare, uno per riga.

Esempio:

```text
Ciao!
Come va?
Messaggio automatico
Test bot
```

---

## 2. config.txt

Contiene il delay (in secondi) tra un messaggio e l'altro.

Esempio:

```text
5
```

Questo significa che il bot aspetterà 5 secondi tra ogni invio.

---

## 3. used_sentences.txt

File generato automaticamente.

Serve per memorizzare le frasi già utilizzate ed evitare ripetizioni.

---

# Utilizzo

Avvia il programma:

```bash
python main.py
```

Vedrai:

```text
=== Sentence Bot ===
Commands: start | stop | quit
```

---

# Comandi

## start

Avvia il bot.

Al primo avvio ti verrà chiesto di cliccare nella posizione dove il bot dovrà scrivere i messaggi.

---

## stop

Ferma temporaneamente il bot.

---

## quit

Chiude completamente il programma.

---

# Come funziona

1. Il programma legge le frasi da `sentences.txt`
2. Seleziona una frase casuale non ancora usata
3. Copia il testo negli appunti
4. Clicca nella posizione selezionata
5. Incolla il messaggio
6. Preme `ENTER`
7. Aspetta il delay configurato
8. Ripete il processo

---

# Note Importanti

* Non muovere il mouse durante l'automazione per evitare click indesiderati
* Funziona solo mentre la finestra target è aperta
* Il programma usa:

  * `pyautogui` per mouse e tastiera
  * `pyperclip` per gli appunti
  * `pynput` per catturare il click iniziale

---

# Esempio d'uso

1. Apri una chat o un'applicazione
2. Avvia il bot
3. Digita:

```text
start
```

4. Clicca sulla casella di testo della chat
5. Il bot inizierà a inviare messaggi automaticamente

---

# Disclaimer

Usa questo software responsabilmente.

L'automazione di messaggi potrebbe violare i termini di servizio di alcune piattaforme.
