from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import engine, SessionLocal
import models
import requests
from datetime import datetime
from fastapi.middleware.cors import CORSMiddleware

models.Base.metadata.create_all(bind=engine)

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Funkcja pomocnicza: otwiera połączenie z bazą i zamyka je po użyciu
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def read_root():
    return {"message": "Backend dziala!"}


@app.post("/currencies/fetch")
def fetch_currencies(db: Session = Depends(get_db)):
    # 1. Pobierz aktualną tabelę A z API NBP
    url = "https://api.nbp.pl/api/exchangerates/tables/a/?format=json"
    response = requests.get(url)
    data = response.json()

    # 2. Wyciągnij tabelę i jej datę
    table = data[0]
    effective_date = datetime.strptime(table["effectiveDate"], "%Y-%m-%d").date()

    # 3. Przejdź po wszystkich kursach i zapisz do bazy
    added = 0
    for rate in table["rates"]:
        exists = db.query(models.ExchangeRate).filter(
            models.ExchangeRate.currency_code == rate["code"],
            models.ExchangeRate.effective_date == effective_date
        ).first()
        if exists:
            continue

        new_rate = models.ExchangeRate(
            currency_code=rate["code"],
            currency_name=rate["currency"],
            effective_date=effective_date,
            mid_rate=rate["mid"]
        )
        db.add(new_rate)
        added += 1

    db.commit()
    return {"message": f"Pobrano dane z dnia {effective_date}", "dodano_kursow": added}
@app.get("/currencies")
def get_currencies(db: Session = Depends(get_db)):
    # Zwraca wszystkie kursy zapisane w bazie
    rates = db.query(models.ExchangeRate).all()
    return rates


@app.get("/currencies/{date}")
def get_currencies_by_date(date: str, db: Session = Depends(get_db)):
    # Zwraca kursy z konkretnej daty (format: RRRR-MM-DD)
    target_date = datetime.strptime(date, "%Y-%m-%d").date()
    rates = db.query(models.ExchangeRate).filter(
        models.ExchangeRate.effective_date == target_date
    ).all()
    return rates

@app.get("/currencies/grouped/{currency_code}")
def get_grouped(currency_code: str, db: Session = Depends(get_db)):
    # Pobierz wszystkie kursy danej waluty
    rates = db.query(models.ExchangeRate).filter(
        models.ExchangeRate.currency_code == currency_code.upper()
    ).all()

    grouped = {}
    for rate in rates:
        d = rate.effective_date
        year = d.year
        quarter = (d.month - 1) // 3 + 1   # wyliczamy kwartal z miesiaca
        month = d.month
        day = d.day

        # Budujemy zagniezdzona strukture: rok -> kwartal -> miesiac -> dni
        grouped.setdefault(year, {})
        grouped[year].setdefault(f"Q{quarter}", {})
        grouped[year][f"Q{quarter}"].setdefault(month, [])
        grouped[year][f"Q{quarter}"][month].append({
            "day": day,
            "date": str(d),
            "mid_rate": float(rate.mid_rate)
        })

    return grouped
    
@app.post("/currencies/fetch-range")
def fetch_range(start: str, end: str, db: Session = Depends(get_db)):
    # Pobiera tabele A z zakresu dat (max 93 dni wg NBP)
    url = f"https://api.nbp.pl/api/exchangerates/tables/a/{start}/{end}/?format=json"
    response = requests.get(url)

    if response.status_code != 200:
        return {"message": "Blad pobierania z NBP (sprawdz daty, max 93 dni)", "dodano_kursow": 0}

    data = response.json()
    added = 0

    # data to lista tabel - po jednej na kazdy dzien
    for table in data:
        effective_date = datetime.strptime(table["effectiveDate"], "%Y-%m-%d").date()
        for rate in table["rates"]:
            exists = db.query(models.ExchangeRate).filter(
                models.ExchangeRate.currency_code == rate["code"],
                models.ExchangeRate.effective_date == effective_date
            ).first()
            if exists:
                continue

            new_rate = models.ExchangeRate(
                currency_code=rate["code"],
                currency_name=rate["currency"],
                effective_date=effective_date,
                mid_rate=rate["mid"]
            )
            db.add(new_rate)
            added += 1

    db.commit()
    return {"message": f"Pobrano dane z zakresu {start} - {end}", "dodano_kursow": added}