# ⭐ Le Stelline

App per premiare i bambini con le stelline: ogni buona azione vale 1 ⭐ e, al raggiungimento dell'obiettivo, arriva il premio!

## Come funziona

- **Una card per ogni bambino** (di partenza: Ludovico, 6 anni e Francesco, 10 anni) con contatore di stelline e barra di avanzamento verso il premio.
- **Dai stellina** ⭐: tocca il pulsante e scegli l'azione compiuta (sistemare i vestiti, rifare il letto, lavarsi i denti…) oppure scrivi un motivo personalizzato.
- **Togli stellina** −: richiede sempre una motivazione (con suggerimenti rapidi: capricci, litigi…).
- **Traguardo raggiunto** 🎉: coriandoli, banner con il premio e pulsante "Premio consegnato" che azzera il conteggio per ricominciare.
- **Diario** 📖: storico di ogni stellina data o tolta, con motivazione, data e ora.

## Impostazioni (⚙️)

- Modifica nome, età e colore di ogni bambino
- **Obiettivo di stelline diverso per ogni bambino** (es. 10 per Ludovico, 15 per Francesco)
- **Premio diverso per ogni bambino**
- Aggiungi o elimina bambini
- Aggiungi o rimuovi le azioni da premiare (con emoji a scelta)

## 🎮 Acchiappa le Stelline (minigioco)

Dal pulsante 🎮 in alto si apre `game.html`: un minigioco per i bambini.

- Muovi il cestino 🧺 con il dito (o con le frecce della tastiera) per prendere le stelle che cadono.
- ⭐ vale 1 punto, la stella speciale 🌟 vale 5.
- Le nuvole 🌧️ tolgono una vita: con 3 nuvole prese la partita finisce.
- La partita dura 60 secondi e la velocità aumenta man mano.
- Il record viene salvato sul dispositivo (localStorage).

## Uso

È un singolo file HTML senza dipendenze: apri `index.html` in un browser (funziona benissimo anche da telefono). I dati vengono salvati in locale nel browser (localStorage), quindi usa sempre lo stesso dispositivo per tenere il conteggio.

Per averla online, attiva GitHub Pages su questo repository (Settings → Pages → deploy dal branch principale).
