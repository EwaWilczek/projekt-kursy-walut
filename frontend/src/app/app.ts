import { Component } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';

@Component({
  selector: 'app-root',
  imports: [CommonModule, FormsModule],
  templateUrl: './app.html',
  styleUrl: './app.css'
})
export class App {
  rates: any[] = [];                   // pobrane kursy (tabela)
  message: string = '';                // komunikat dla uzytkownika
  grouped: any = {};                   // pogrupowane dane (rok->kwartal->...)
  selectedCurrency: string = 'USD';    // wybrana waluta

  constructor(private http: HttpClient) {}

  objectKeys(obj: any): string[] {
    return obj ? Object.keys(obj) : [];
  }

  fetchFromNbp() {
    this.message = 'Pobieranie...';
    this.http.post('http://127.0.0.1:8000/currencies/fetch', {}).subscribe({
      next: (res: any) => {
        this.message = res.message;
        this.loadRates();
      },
      error: () => { this.message = 'Blad pobierania z NBP'; }
    });
  }

  loadRates() {
    this.http.get('http://127.0.0.1:8000/currencies').subscribe({
      next: (res: any) => { this.rates = res; },
      error: () => { this.message = 'Blad wczytywania danych'; }
    });
  }

  loadGrouped() {
    this.message = 'Ladowanie pogrupowanych danych...';
    this.http.get('http://127.0.0.1:8000/currencies/grouped/' + this.selectedCurrency).subscribe({
      next: (res: any) => {
        this.grouped = res;
        this.message = 'Dane pogrupowane dla ' + this.selectedCurrency;
      },
      error: () => { this.message = 'Blad ladowania pogrupowanych danych'; }
    });
  }
}