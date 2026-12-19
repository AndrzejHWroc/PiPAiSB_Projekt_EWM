
# Plik: database/models.py

from sqlalchemy import Boolean, String, Text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from datetime import date
from sqlalchemy import Date, ForeignKey, UniqueConstraint


# Klasa bazowa dla wszystkich modeli bazy danych
class Base(DeclarativeBase):
    pass


# Model produktu magazynowego
class Product(Base):
    __tablename__ = "products"

    # Klucz główny produktu
    id: Mapped[int] = mapped_column(primary_key=True)

    # Unikalny kod produktu
    product_code: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False
    )

    # Nazwa produktu
    name: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    # Dodatkowy opis produktu
    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    # Informacja, czy produkt jest aktywny
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False
    )

# Model dostawcy
class Supplier(Base):
    __tablename__ = "suppliers"

    # Klucz główny dostawcy
    id: Mapped[int] = mapped_column(primary_key=True)

    # Unikalny kod dostawcy
    supplier_code: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False
    )

    # Nazwa dostawcy
    name: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    # Numer identyfikacji podatkowej
    tax_number: Mapped[str | None] = mapped_column(
        String(20),
        nullable=True
    )

    # Dane kontaktowe
    contact_details: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    # Informacja, czy dostawca jest aktywny
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False
    )

# Model pracownika magazynu
class Employee(Base):
    __tablename__ = "employees"

    # Klucz główny pracownika
    id: Mapped[int] = mapped_column(primary_key=True)

    # Sześciocyfrowy numer SAP pracownika
    sap_employee_id: Mapped[str] = mapped_column(
        String(6),
        unique=True,
        nullable=False
    )

    # Imię pracownika
    first_name: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    # Nazwisko pracownika
    last_name: Mapped[str] = mapped_column(
        String(80),
        nullable=False
    )

    # Informacja, czy pracownik jest aktywny
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False
    )

# Model lokalizacji magazynowej
class WarehouseLocation(Base):
    __tablename__ = "warehouse_locations"

    # Klucz główny lokalizacji
    id: Mapped[int] = mapped_column(primary_key=True)

    # Unikalny kod lokalizacji, np. A-01-02
    location_code: Mapped[str] = mapped_column(
        String(30),
        unique=True,
        nullable=False
    )

    # Opis lokalizacji
    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    # Informacja, czy lokalizacja jest aktywna
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False
    )

# Model partii produktu
class ProductBatch(Base):
    __tablename__ = "product_batches"

    # Klucz główny partii
    id: Mapped[int] = mapped_column(primary_key=True)

    # Produkt, do którego należy partia
    product_id: Mapped[int] = mapped_column(
        ForeignKey("products.id"),
        nullable=False
    )

    # Numer partii producenta
    batch_number: Mapped[str] = mapped_column(
        String(80),
        nullable=False
    )

    # Termin ważności partii (może nie występować)
    expiry_date: Mapped[date | None] = mapped_column(
        Date,
        nullable=True
    )

    # Numer partii musi być unikalny w obrębie danego produktu
    __table_args__ = (
        UniqueConstraint(
            "product_id",
            "batch_number",
            name="uq_product_batch_number"
        ),
    )

