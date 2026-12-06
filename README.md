# Pharmatrack

An offline inventory tracker for small pharmacies, focused on batches and expiry. It helps a pharmacy sell stock that is expiring soon first, so it avoids losses from expired medicine.

## Status

Sprint 1 is a terminal app. Stock is kept in memory only, so it is cleared every time the app closes and each start begins with empty stock.

## Setup

**Tools used**

| Tool   | Version |
|--------|---------|
| Python | 3.14.4  |
| pytest | 9.2.0   |
| ruff   | (linter) |

**Steps**

1. Clone the repository and move into its folder.
2. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Running the app

```bash
python main.py
```

You will see the menu:

```text
0. Exit the program
1. Add medicine
2. List medicines
3. Search medicines by name
4. Expiring soon
Choose an option:
```

## Running the tests

```bash
pytest -v
```

## Sample session

### Adding a batch

```text
Choose an option:1
Enter the name of the medicine Dolo
Enter the strength of the medicine 500mg
Enter the batch number of the medicine a4b5kq
Enter the expiry for the batch 02/2027
Enter the quantity 69
Batch is added to the inventory...
```

### Listing the stock

```text
Choose an option:2
| Name | Strength | Batch Number | Expiry | Quantity |
| dolo | 500mg | a4b5kq | 02/2027 | 80 |
```

### Searching by name

```text
Choose an option:3
Enter the name of the medicine dolo
| Name | Strength | Batch Number | Expiry | Quantity |
| dolo | 625mg | a3fk1 | 11/2026 | 80 |
| dolo | 500mg | a4rk1 | 02/2027 | 80 |
```

### Expiring soon

```text
Choose an option:4
Show medicines expiring within how many days?400
Expiring in the next 400 days
| Name | Strength | Batch Number | Expiry | Quantity |
| dolo | 500mg | a4rk1 | 02/2027 | 80 |
```

### Exiting the program

```text
Choose an option:0
Goodbye, stopping the program
```

## Rules the app follows

1. An expiry entered as MM/YYYY is treated as the last day of that month.
2. A batch is identified by its medicine plus its batch number.
3. The same batch entered again with a different expiry is rejected.
4. Expired stock is excluded from the "Expiring soon" view.
5. The soonest expiry is shown first.

## Known limitations

- Data is not saved and is erased every time the app closes.
- The app is English only.
- The app runs in the terminal only.
- Expired stock is not shown in any view yet.

## Roadmap

Sprint 2 will add a persistence layer so stock is saved between runs. A user interface may follow in a later sprint, if possible.