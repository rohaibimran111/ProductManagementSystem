# Product Management System

## Project Description

The Product Management System is a Python-based application designed to manage product information efficiently. It is suitable for different types of businesses and provides a simple menu-driven interface for managing inventory.

## Features

1. **Add Product** – Add new products to the inventory.
2. **Search Product** – Find a specific product using its ID.
3. **Show All Products** – Display all available products.
4. **Remove Product** – Delete a product from the inventory.
5. **Exit** – Close the application.

## Product Information

Each product contains the following details:

- Product ID
- Product Name
- Product Price
- Product Quantity
- Product Category

## Input Validation

The system includes input validation to maintain accurate product information.

- Prevents negative values where they are not allowed.
- Rejects text and decimal values for integer-only fields.
- Ensures required text fields are not empty.
- Validates product information before processing.

## Technologies Used

- Python
- Object-Oriented Programming (OOP)
- JSON File Handling
- Git and GitHub

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/rohaibimran111/ProductManagementSystem.git
```

### 2. Navigate to the Project Folder

```bash
cd ProductManagementSystem
```

### 3. Run the Application

```bash
python main.py
```

## Usage

After launching the application, select an option from the main menu and follow the on-screen instructions.

To add a product, select **Add Product** and enter the required product information.

The application validates the entered information and provides feedback based on the selected operation.

## Project Structure

```text
ProductManagementSystem/
│
├── main.py
├── product.py
├── inventory.py
├── storage.py
├── products.json
├── .gitignore
└── README.md
```
## Application Preview

### Main Menu
![Product Management System Main Menu](screenshots/main-menu.png)
## Development Workflow

This project uses Git and GitHub for version control.

## Search Feature Improvement

Working on Issue #2: Improve Product Search Feature.