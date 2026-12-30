# Language Tracker app
## Obiettivo
Creare una piccola applicazione in Python che crea e gestisce, con Pandas, un file CSV per tracciare lo studio delle lingue straniere.

## Caratteristiche del programma
- Si usa con comandi da terminale: `add`, `log`, `list`, `update`, `delete`
- I nomi di comandi, opzioni e colonne sono in inglese
- Crea il file CSV se non esiste, con le sessioni iniziali (seed)
- Legge il file in locale e permette di modificarlo tramite operazioni CRUD
- Il CSV si può importare in Google Sheets, solo per consultarlo: i dati si modificano sempre dall'app

### Esempi di comandi
```
uv run main.py add --language German --listening 10 --reading 20 --writing 10 --vocabulary 20 --notes "Farm der Tiere, Kapitel II"
uv run main.py log
uv run main.py list
uv run main.py list --language German
uv run main.py update 3 --reading 30
uv run main.py delete 3
```

### Comportamento
- `add`: aggiunge sempre una nuova riga
- `log`: chiede i dati di una sessione alla volta e la salva subito; ripete la domanda se un valore non è valido e termina con `stop`
- `list`: mostra le righe e il tempo totale di ognuna; il filtro per lingua ignora maiuscole e minuscole
- `update`: cambia solo i campi indicati
- `delete`: chiede conferma prima di eliminare
- Se l'ID non esiste o un valore non è valido, l'app mostra un messaggio chiaro e non modifica il file

## Caratteristiche dei dati nel CSV
Ogni riga riguarda una sola lingua. Se in un giorno studio 3 o 4 lingue, aggiungo 3 o 4 righe.

| Colonna | Regola |
|---|---|
| `id` | numero intero unico, assegnato dall'app |
| `day` | formato `AAAA-MM-GG`; se non indicata, è oggi |
| `language` | testo obbligatorio |
| `speaking` | minuti, numero intero da 0 in su |
| `listening` | minuti, numero intero da 0 in su |
| `reading` | minuti, numero intero da 0 in su |
| `writing` | minuti, numero intero da 0 in su |
| `vocabulary` | minuti, numero intero da 0 in su |
| `grammar` | minuti, numero intero da 0 in su |
| `notes` | testo libero sulle attività svolte, ammette link esterni; può essere vuoto |

- I minuti non indicati valgono 0
- Il livello non viene salvato, perché non cambia da una sessione all'altra
- Il tempo totale è la somma delle sei attività: viene calcolato e non salvato nel CSV

### Esempio
Il 28/12/2026 ho studiato 1 ora di Tedesco:

| id | day | language | speaking | listening | reading | writing | vocabulary | grammar | notes |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-12-28 | German | 0 | 10 | 20 | 10 | 20 | 0 | Libro Farm der Tiere Kapitel II 3 pagine e lavoro sul lessico del capitolo |

## Versioni
1. **v1:** `add` e `list`, poi `update`, `delete` e `log`
2. **v2:** totali per lingua e per settimana
3. **v3, solo se possibile:** grafici elaborati con i dati

### Task della v2
- [ ] Decidere il nome del comando (proposta: `stats`)
- [ ] Decidere quando inizia la settimana (proposta: da lunedì a domenica)
- [ ] Aggiungere il comando in `build_parser()` e in `main.py`
- [ ] Mostrare il tempo totale per lingua
- [ ] Mostrare il tempo totale per settimana
- [ ] Mostrare un messaggio chiaro se non ci sono sessioni
- [ ] Calcolare i totali senza salvarli nel CSV
- [ ] Aggiornare `README.md` e `notes.md`

## Tecnologie
- Python
- Pandas
- argparse (già incluso in Python)
- uv
