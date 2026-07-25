from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Text

from config.database import Base


class Product(Base):

    __tablename__ = "product"

    id = Column(Integer, primary_key=True, index=True)

    serial_no = Column(Integer)

    product_name = Column(String(255))

    product_category = Column(String(255))

    product_code = Column(String(100))

    supplier_code = Column(String(100))

    packing_form = Column(String(50))

    packing_type = Column(String(100))

    packing_formats = Column(Text)

    loading_type_with_pallet = Column(Text)

    loading_type_without_pallet = Column(Text)

    country = Column(String(100))