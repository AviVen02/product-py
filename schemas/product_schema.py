from pydantic import BaseModel


class ProductCreate(BaseModel):

    serial_no: int

    product_name: str

    product_category: str

    product_code: str

    supplier_code: str

    packing_form: str

    packing_type: str

    packing_formats: str

    loading_type_with_pallet: str

    loading_type_without_pallet: str

    country: str