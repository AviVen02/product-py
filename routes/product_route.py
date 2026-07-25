from fastapi import APIRouter
from fastapi import Depends
from models.product import Product
from schemas.product_schema import ProductCreate
from sqlalchemy.orm import Session
from fastapi import UploadFile
from fastapi import File
import pandas as pd
from config.database import SessionLocal
from fastapi import Query
from dependences.auth import get_current_user

router = APIRouter()


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


@router.get("/products")
def get_products(
        current_user=Depends(get_current_user),

    db: Session = Depends(get_db)
):

    products = db.query(Product).all()

    return products


@router.post("/products")
def create_product(
        product: ProductCreate,
        db: Session = Depends(get_db)
):

    new_product = Product(

        serial_no=product.serial_no,
        product_name=product.product_name,
        product_category=product.product_category,
        product_code=product.product_code,
        supplier_code=product.supplier_code,
        packing_form=product.packing_form,
        packing_type=product.packing_type,
        packing_formats=product.packing_formats,
        loading_type_with_pallet=
            product.loading_type_with_pallet,
        loading_type_without_pallet=
            product.loading_type_without_pallet,
        country=product.country
    )

    db.add(new_product)

    db.commit()

    db.refresh(new_product)

    return new_product
    



@router.delete("/products/{product_code}")
def delete_product(
        product_code: str,
        db: Session = Depends(get_db)
):

    product = db.query(Product)\
                .filter(Product.product_code == product_code)\
                .first()

    if not product:
        return {
            "message": "Product Not Found"
        }

    db.delete(product)

    db.commit()

    return {
        "message": f"Product {product_code} deleted successfully"
    }

@router.get("/products/code/{product_code}")
def get_product_by_code(
    product_code: str,
    db: Session = Depends(get_db)
):
    product = db.query(Product).filter(
        Product.product_code == product_code
    ).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return product

@router.put("/products/{id}")
def update_product(
        id: int,
        product: ProductCreate,
        db: Session = Depends(get_db)
):

    existing_product = db.query(Product)\
                         .filter(Product.id == id)\
                         .first()

    if not existing_product:
        return {
            "message": "Product Not Found"
        }

    existing_product.serial_no = product.serial_no
    existing_product.product_name = product.product_name
    existing_product.product_category = product.product_category
    existing_product.product_code = product.product_code
    existing_product.supplier_code = product.supplier_code
    existing_product.packing_form = product.packing_form
    existing_product.packing_type = product.packing_type
    existing_product.packing_formats = product.packing_formats
    existing_product.loading_type_with_pallet = \
        product.loading_type_with_pallet
    existing_product.loading_type_without_pallet = \
        product.loading_type_without_pallet
    existing_product.country = product.country

    db.commit()

    db.refresh(existing_product)

    return existing_product

@router.post("/upload")
async def upload_excel(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    print("Uploaded File:", file.filename)

    # Read Excel
    df = pd.read_excel(file.file, header=1)

    inserted_count = 0
    updated_count = 0

    for _, row in df.iterrows():

        product_code = str(row["Product code"]).strip()

        # Check existing product
        existing_product = db.query(Product).filter(
            Product.product_code == product_code
        ).first()

        if existing_product:

            # UPDATE
            existing_product.serial_no = row["S.no"]
            existing_product.product_name = row["Product name"]
            existing_product.product_category = row["Product category"]
            existing_product.supplier_code = row["Supplier code"]
            existing_product.packing_form = row["Packing Form(ml,ltr)"]
            existing_product.packing_type = row["Packing Type"]
            existing_product.packing_formats = row["Packing Formts"]
            existing_product.loading_type_with_pallet = row["Loading Type(with pallet)"]
            existing_product.loading_type_without_pallet = row["Loading Type(without pallet)"]
            existing_product.country = row["Country"]

            updated_count += 1

        else:

            # INSERT
            product = Product(
                serial_no=row["S.no"],
                product_name=row["Product name"],
                product_category=row["Product category"],
                product_code=product_code,
                supplier_code=row["Supplier code"],
                packing_form=row["Packing Form(ml,ltr)"],
                packing_type=row["Packing Type"],
                packing_formats=row["Packing Formts"],
                loading_type_with_pallet=row["Loading Type(with pallet)"],
                loading_type_without_pallet=row["Loading Type(without pallet)"],
                country=row["Country"]
            )

            db.add(product)
            inserted_count += 1

    db.commit()

    return {
        "message": "Excel processed successfully",
        "inserted_records": inserted_count,
        "updated_records": updated_count
    }


@router.get("/products/search")
def search_products(
    product_code: str = Query(None),
    product_name: str = Query(None),
    product_category: str = Query(None),
    db: Session = Depends(get_db)
):
    query = db.query(Product)

    if product_code:
        query = query.filter(Product.product_code == product_code)

    if product_name:
        query = query.filter(
            Product.product_name.ilike(f"%{product_name}%")
        )

    if product_category:
        query = query.filter(
            Product.product_category.ilike(f"%{product_category}%")
        )

    products = query.all()

    return products