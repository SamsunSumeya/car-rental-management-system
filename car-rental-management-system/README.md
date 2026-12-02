# Car Rental Management System

My first Python project: a console-based car rental management system that uses text files to store vehicle, customer, rental and transaction records.

## Features

- List available vehicles
- Register new customers during rental
- Rent and return vehicles
- Calculate rental charges using the daily rate and rental duration
- Record completed transactions and calculate total earnings

## Technologies

- Python 3
- Python standard library (`datetime`)
- Text-file storage
- Command-line interface

## Getting started

Download or clone this repository. Open a terminal in the repository folder and run:

```bash
python project.py
```

On systems where Python 3 is invoked as `python3`, use `python3 project.py` instead. No external packages are required.

## Example

Select option `1` to list vehicles, `2` to rent a vehicle, `3` to return it, `4` to calculate earnings, and `5` to exit. For a demonstration, rent `DEMO-101` using a fictional customer with birthdate `01/01/2000`, then return it using the same details. The daily rate for this sample vehicle is €45.

## Data files

| File | Format (comma-separated, no header) |
| --- | --- |
| `vehicles.txt` | Plate number, vehicle name, daily rate |
| `customers.txt` | Birthdate (dd/mm/yyyy), first name, last name, email |
| `rentedVehicles.txt` | Plate number, birthdate, rental timestamp (dd/mm/yyyy HH:MM) |
| `transActions.txt` | Plate number, birthdate, start timestamp, end timestamp, rental days, total price |

The vehicle entries are fictional sample data. The other files start empty and are updated by the program. Use fictional customer information only; never commit real personal information.

## Learning outcomes

This beginner project demonstrates functions, loops, conditionals, lists, string operations, reading and writing files, and date/time calculations.

## Current limitations

- Vehicle existence and availability are not validated before renting.
- Customers are identified by birthdate, which is not unique.
- Input validation and error handling are limited.
- Rental duration uses elapsed whole days plus one rather than calendar-day boundaries.
- Data is stored in local text files rather than a database.

This is a learning project, not a production-ready rental system.
