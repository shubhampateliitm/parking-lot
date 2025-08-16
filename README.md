# Parking Lot System

This is a web-based Parking Lot Management System built with Flask and SQLAlchemy. It allows for managing parking spots, issuing tickets, processing payments, and provides an administrative interface to visualize the system's state.

## High-Level Design

The system follows a layered architecture to ensure separation of concerns, maintainability, and scalability:

1.  **Presentation Layer (Flask Views):** Handles HTTP requests and responses. It uses Flask Blueprints to organize routes for the main UI, admin portal, and API endpoints. It interacts with the Service Layer.
2.  **Service Layer (`parking_lot_system/services.py`):** Contains the core business logic of the application. It orchestrates operations by interacting with the Repository Layer. This layer is independent of the web framework, making it reusable and testable.
3.  **Repository Layer (`parking_lot_system/repositories.py`):** Abstracts the data access logic. It provides methods for interacting with the database (CRUD operations) for specific entities (Spots, Tickets). It uses SQLAlchemy for ORM capabilities.
4.  **Domain Model (`parking_lot_system/domain.py`):** Defines the core entities and their relationships (e.g., `Vehicle`, `ParkingSpot`). These are plain Python objects that represent the business concepts.
5.  **Data Layer (SQLAlchemy Models in `parking_lot_system/database.py`):** Defines the database schema and maps Python objects to database tables using SQLAlchemy's ORM capabilities.
6.  **Configuration (`config.py`):** Centralizes all application settings, such as database URI and parking rates.

## Design Patterns Used

This project incorporates several design patterns to enhance its structure, maintainability, and scalability:

-   **Repository Pattern:** Implemented in `parking_lot_system/repositories.py`, this pattern abstracts the data access logic from the business logic. It provides a clean API for interacting with the database, making the system independent of the specific ORM or database technology used.

-   **Service Layer Pattern:** The `parking_lot_system/services.py` module represents the Service Layer. This pattern encapsulates the business logic, acting as an intermediary between the presentation layer (Flask views) and the data access layer (repositories). It orchestrates operations and ensures that business rules are applied consistently.

-   **Dependency Injection:** Used throughout the application, particularly in the `ParkingLotService` and API views. Instead of components creating their dependencies, these dependencies (e.g., repositories) are provided to them. This promotes loose coupling, making components easier to test and replace.

-   **Singleton Pattern (Conceptual):** While not strictly enforced at the code level for the `ParkingLot` class (as its state is now persisted in the database and the service is instantiated), the overall design of a single, central `ParkingLotService` managing the entire parking lot's operations conceptually aligns with the Singleton pattern, ensuring a single point of control for the parking system's business logic.

## Class Diagram

```mermaid
classDiagram
    direction LR

    class Config{
        +SQLALCHEMY_DATABASE_URI
        +HOURLY_RATES
    }

    class SQLAlchemy{
        +db
    }

    class Spot{
        +id
        +spot_type
        +is_free
        +vehicle_license_plate
    }

    class Ticket{
        +id
        +ticket_no
        +license_plate
        +entry_time
        +exit_time
        +amount
        +status
    }

    class BaseRepository{
        +get_all()
        +get_by_id()
        +add()
        +delete()
    }

    class SpotRepository{
        +find_free_spot()
        +find_by_vehicle_license_plate()
    }

    class TicketRepository{
        +get_all_active_tickets()
        +find_by_ticket_no()
    }

    class ParkingLotService{
        +spot_repository
        +ticket_repository
        +get_all_spots()
        +add_spot()
        +remove_spot()
        +find_free_spot()
        +issue_ticket()
        +process_payment()
        +free_up_spot()
    }

    class Vehicle{
        +license_no
        +assign_ticket()
    }

    class ParkingSpot{
        +id
        +is_free
        +assign_vehicle()
        +remove_vehicle()
    }

    class Car
    class Truck
    class Bike
    class Van
    class Handicapped
    class Compact
    class Large
    class MotorCycleSpot

    class FlaskApp{
        +app
    }

    class Blueprint{
        +main_bp
        +admin_bp
        +api_bp
    }

    Config -- FlaskApp : uses
    SQLAlchemy -- FlaskApp : initializes
    Spot -- SQLAlchemy : maps to
    Ticket -- SQLAlchemy : maps to

    BaseRepository <|-- SpotRepository
    BaseRepository <|-- TicketRepository

    SpotRepository -- Spot : manages
    TicketRepository -- Ticket : manages

    ParkingLotService -- SpotRepository : uses
    ParkingLotService -- TicketRepository : uses

    FlaskApp -- Blueprint : registers
    Blueprint -- ParkingLotService : uses

    Vehicle <|-- Car
    Vehicle <|-- Truck
    Vehicle <|-- Bike
    Vehicle <|-- Van

    ParkingSpot <|-- Handicapped
    ParkingSpot <|-- Compact
    ParkingSpot <|-- Large
    ParkingSpot <|-- MotorCycleSpot

    ParkingLotService .. Vehicle : interacts with
    ParkingLotService .. ParkingSpot : interacts with

```

## Low-Level Design

### `parking_lot_system/database.py`

This module defines the SQLAlchemy models (`Spot` and `Ticket`) that directly map to the database tables. It also initializes the `db` object, which is the SQLAlchemy instance used for database operations.

### `parking_lot_system/repositories.py`

This module implements the Repository Pattern. `BaseRepository` provides common CRUD operations. `SpotRepository` and `TicketRepository` extend `BaseRepository` and provide specific query methods for `Spot` and `Ticket` entities, respectively. They abstract away the SQLAlchemy query details from the service layer.

### `parking_lot_system/services.py`

This module contains the `ParkingLotService` class, which encapsulates the core business logic. It depends on `SpotRepository` and `TicketRepository` (injected via the constructor) to perform data operations. This separation ensures that the business logic is not coupled to the data access mechanism.

### `parking_lot_system/domain.py`

This module defines the core domain entities like `Vehicle` (and its subclasses `Car`, `Truck`, `Bike`, `Van`) and `ParkingSpot` (and its subclasses `Handicapped`, `Compact`, `Large`, `MotorCycleSpot`). These are simple Python classes that represent the real-world concepts in the parking lot system.

### `config.py`

This file defines the `Config` class, which holds application-wide settings such as the SQLAlchemy database URI and the hourly parking rates for different vehicle types.

### `app.py`

This is the main Flask application entry point. It initializes the Flask app, loads the configuration from `config.py`, initializes SQLAlchemy with the app, and registers the various Blueprints (main UI, admin, API) that define the application's routes. It also configures basic logging.

### `parking_lot_system/views/`

This directory contains the Flask Blueprints:

-   `main_views.py`: Handles routes for the main user interface.
-   `admin_views.py`: Handles routes for the administrative portal, displaying database state and allowing management of spots.
-   `api_views.py`: Handles API endpoints for interacting with the parking lot system (e.g., entering/exiting vehicles, getting status). These views interact with the `ParkingLotService`.

## Setup and Usage

### Prerequisites

-   Python 3.8+
-   pip (Python package installer)
-   Docker (for containerized deployment)

### Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository_url>
    cd design_a_parkinglot
    ```

2.  **Create and activate a virtual environment (recommended for local development):**
    ```bash
    python3 -m venv venv
    # On macOS/Linux:
    source venv/bin/activate
    # On Windows:
    .\venv\Scripts\activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

### Running the Application

#### Locally (using Python)

To start the Flask development server:

```bash
python3 app.py
```

The application will be accessible at `http://127.0.0.1:5000/`.

#### Using Docker

1.  **Build the Docker image:**
    ```bash
    docker build -t parking-lot-system .
    ```

2.  **Run the Docker container:**
    ```bash
    docker run -p 5000:5000 parking-lot-system
    ```

    The application will be accessible at `http://localhost:5000/`.

### Using the Application

-   **Main UI:** Access the main parking lot interface at `http://127.0.0.1:5000/` (or `http://localhost:5000/` if using Docker). Here you can simulate vehicles entering and exiting, and view the real-time status of parking spots.
-   **Admin Portal:** Access the administrative interface at `http://127.0.0.1:5000/admin` (or `http://localhost:5000/admin` if using Docker). From here, you can:
    -   Add new parking spots (Compact, Large, Motorcycle, Handicapped).
    -   Remove existing parking spots.
    -   View the complete state of the `spots` and `tickets` tables in the database.
    -   View the total revenue collected.

### Database

The application uses SQLite for data storage. The database file (`parking_lot.db`) will be created automatically in the project root directory when you run `app.py` for the first time (or inside the Docker container's `/app` directory).
