# Zaczynamy od gotowego obrazu z Pythonem 3.11
FROM python:3.11-slim

# Ustawiamy folder roboczy wewnatrz kontenera
WORKDIR /app

# Kopiujemy liste bibliotek i instalujemy je
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Kopiujemy reszte kodu backendu do kontenera
COPY . .

# Mowimy, ze aplikacja dziala na porcie 8000
EXPOSE 8000

# Komenda uruchamiajaca serwer (host 0.0.0.0 = dostepny z zewnatrz kontenera)
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]