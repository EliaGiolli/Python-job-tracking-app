# Language Tracker app
## Obiettivo
Creare una piccola applicazione in Python che crea e gestisce, con Pandas, un file CSV per tracciare lo studio delle lingue straniere.

## Caratteristiche del programma
- Si usa con comandi da terminale: `add`, `list`, `update`, `delete`
- Crea il file CSV se non esiste
- Legge il file in locale e permette di modificarlo tramite operazioni CRUD
- Il CSV si può importare in Google Sheets, solo per consultarlo: i dati si modificano sempre dall'app

### Esempi di comandi
```
uv run main.py add --lingua Tedesco --livello B1 --ascolto 10 --lettura 20 --scrittura 10 --lessico-grammatica 20 --note "Farm der Tiere, Kapitel II"
uv run main.py list
uv run main.py list --lingua Tedesco
uv run main.py update 3 --lettura 30
uv run main.py delete 3
```

### Comportamento
- `add`: aggiunge sempre una nuova riga
- `list`: mostra le righe e il tempo totale di ognuna
- `update`: cambia solo i campi indicati
- `delete`: chiede conferma prima di eliminare
- Se l'ID non esiste o un valore non è valido, l'app mostra un messaggio chiaro e non modifica il file

## Caratteristiche dei dati nel CSV
Ogni riga riguarda una sola lingua. Se in un giorno studio 3 o 4 lingue, aggiungo 3 o 4 righe.

| Colonna | Regola |
|---|---|
| `id` | numero intero unico, assegnato dall'app |
| `data` | formato `AAAA-MM-GG`; se non indicata, è oggi |
| `lingua` | testo obbligatorio |
| `livello` | A1, A2, B1, B2, C1 o C2 |
| `conversazione` | minuti, numero intero da 0 in su |
| `ascolto` | minuti, numero intero da 0 in su |
| `lettura` | minuti, numero intero da 0 in su |
| `scrittura` | minuti, numero intero da 0 in su |
| `lessico_grammatica` | minuti, numero intero da 0 in su |
| `note` | testo libero sulle attività svolte, ammette link esterni; può essere vuoto |

- I minuti non indicati valgono 0
- Il tempo totale è la somma delle cinque attività: viene calcolato e non salvato nel CSV

### Esempio
Il 28/12/2026 ho studiato 1 ora di Tedesco (il livello B1 è solo un esempio):

| id | data | lingua | livello | conversazione | ascolto | lettura | scrittura | lessico_grammatica | note |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-12-28 | Tedesco | B1 | 0 | 10 | 20 | 10 | 20 | Libro Farm der Tiere Kapitel II 3 pagine e lavoro sul lessico del capitolo |

## Versioni
1. **v1:** `add` e `list`, poi `update` e `delete`
2. **v2:** totali per lingua e per settimana
3. **v3, solo se possibile:** grafici elaborati con i dati

## Tecnologie
- Python
- Pandas
- argparse (già incluso in Python)
- uv
