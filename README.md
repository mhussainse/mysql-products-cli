# Flask Product API

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/products` | Get all products |
| GET | `/products/<product_id>` | Get one product |
| POST | `/products` | Create a new product |
| PUT | `/products/<product_id>` | Update a product |
| DELETE | `/products/<product_id>` | Delete a product |

## Product JSON Fields

Each product contains these fields:

- `id` — Unique product ID
- `name` — Product name
- `category` — Product category
- `price` — Product price
- `stock` — Available quantity
- `brand` — Product brand

{
    "name": "Product Name",
    "category": "Category",
    "price": 1000,
    "stock": 10,
    "brand": "Brand Name"
}

## Status Codes

- `200` — Request successful
- `201` — Product created successfully
- `400` — Missing required data
- `404` — Product not found

## Project Structure

- `api.py` — Handles HTTP requests and API responses
- `models.py` — Contains product and database operations
- `db.py` — Creates the MySQL database connection
- `cli.py` — Provides the command-line interface

## How It Works

The API follows this flow:

Postman → api.py → models.py → db.py → MySQL → JSON response

- `api.py` receives the HTTP request and sends the response.
- `models.py` contains the product operations.
- `db.py` connects the application to MySQL.
- MySQL stores the product data.
- The result is returned to the client as a JSON response.

The CLI also uses the same product functions from `models.py`.