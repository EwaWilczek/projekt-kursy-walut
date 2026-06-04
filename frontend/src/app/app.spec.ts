import { TestBed } from '@angular/core/testing';
import { provideHttpClient } from '@angular/common/http';
import { App } from './app';

describe('App', () => {
  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [App],
      providers: [provideHttpClient()]
    }).compileComponents();
  });

  // Test 1: czy komponent w ogole sie tworzy
  it('powinien stworzyc komponent', () => {
    const fixture = TestBed.createComponent(App);
    const app = fixture.componentInstance;
    expect(app).toBeTruthy();
  });

  // Test 2: czy naglowek zawiera "Kursy walut NBP"
  it('powinien wyswietlac naglowek "Kursy walut NBP"', async () => {
    const fixture = TestBed.createComponent(App);
    await fixture.whenStable();
    const compiled = fixture.nativeElement as HTMLElement;
    expect(compiled.querySelector('h1')?.textContent).toContain('Kursy walut NBP');
  });

  // Test 3: czy domyslna waluta to USD
  it('powinien miec domyslna walute USD', () => {
    const fixture = TestBed.createComponent(App);
    const app = fixture.componentInstance;
    expect(app.selectedCurrency).toBe('USD');
  });

  // Test 4: czy lista kursow startuje pusta
  it('powinien zaczynac z pusta lista kursow', () => {
    const fixture = TestBed.createComponent(App);
    const app = fixture.componentInstance;
    expect(app.rates.length).toBe(0);
  });

  // Test 5: czy metoda objectKeys dziala poprawnie
  it('objectKeys powinno zwracac klucze obiektu', () => {
    const fixture = TestBed.createComponent(App);
    const app = fixture.componentInstance;
    const wynik = app.objectKeys({ a: 1, b: 2 });
    expect(wynik).toEqual(['a', 'b']);
  });
});