# SWYNEX Internship – Task 2
## Implement Stock CRUD

### Project Description
This project implements a Stock Management API using Python, Flask, and SQLite. It supports creating, reading, updating, and deleting stock records.

### Technologies Used
- Python
- Flask
- SQLite
- VS Code
- PowerShell

### Project Files
- `app.py` – Flask API and CRUD operations.
- `import_data.py` – Imports practice data from CSV.
- `practice-data.csv` – Sample inventory data.
- `stock.db` – SQLite database.
- `screenshot/` – Project and testing screenshots.

### Database Fields
- `id` – Unique record ID.
- `sku` – Stock keeping unit.
- `name` – Product name.
- `quantity` – Available stock quantity.
- `reorder_level` – Minimum stock level.
- `role` – User role.

### API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/stock` | Create stock |
| GET | `/stock` | View all stock |
| PUT | `/stock/<id>` | Update stock |
| DELETE | `/stock/<id>` | Delete stock |

### How to Run

1. Install Flask:
   `pip install flask`

2. Import sample data:
   `python import_data.py`

3. Start the server:
   `python app.py`

4. Open in browser:
   `http://127.0.0.1:5000/stock`

### Validation
- Create stock record – Tested.
- Read stock records – Tested.
- Update stock record – Tested.
- Delete stock record – Tested.
- Negative quantity rejection – Tested.
- Missing required fields – Tested.

### Assumptions and Limitations
- Sample inventory data is used for testing.
- Negative stock quantities are rejected.
- Each record has a unique internal ID.
- This is a local demonstration API, not a production deployment.
- Authentication and authorization are not implemented.

### Conclusion
The Stock CRUD API was implemented successfully using Flask and SQLite. Basic CRUD operations and input validation were tested locally.