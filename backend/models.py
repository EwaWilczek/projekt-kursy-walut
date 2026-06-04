from sqlalchemy import Column, Integer, String, Date, Numeric
from database import Base

class ExchangeRate(Base):
    __tablename__ = "exchange_rates"

    id = Column(Integer, primary_key=True, index=True)
    currency_code = Column(String(3), index=True)
    currency_name = Column(String)
    effective_date = Column(Date, index=True)
    mid_rate = Column(Numeric(10, 4))