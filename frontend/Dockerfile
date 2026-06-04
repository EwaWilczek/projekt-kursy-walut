# --- ETAP 1: budowanie aplikacji Angular ---
FROM node:22 AS build

WORKDIR /app

# Kopiujemy pliki z lista paczek i instalujemy
COPY package*.json ./
RUN npm install

# Kopiujemy reszte kodu i budujemy aplikacje
COPY . .
RUN npm run build

# --- ETAP 2: serwowanie gotowej aplikacji przez nginx ---
FROM nginx:alpine

# Kopiujemy zbudowana aplikacje z etapu 1 do nginx
COPY --from=build /app/dist/frontend/browser /usr/share/nginx/html

EXPOSE 80