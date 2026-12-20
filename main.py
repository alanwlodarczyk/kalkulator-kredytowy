import pandas as pd
import matplotlib.pyplot as plt

class Kredyt:
    def __init__(self, kwota_kredytu, liczba_lat, procent_skala):

        if isinstance(kwota_kredytu, bool) or not isinstance(kwota_kredytu, (int, float)):
            raise TypeError("Kwota kredytu musi być liczbą")
        if kwota_kredytu <= 0:
            raise ValueError("Kwota kredytu musi być większa od zera")

        if isinstance(liczba_lat, bool) or not isinstance(liczba_lat, int):
            raise TypeError("Liczba lat musi być liczbą całkowitą")
        if liczba_lat <= 0:
            raise ValueError("Liczba lat musi być większa od zera")

        if isinstance(procent_skala, bool) or not isinstance(procent_skala, (int, float)):
            raise TypeError("Oprocentowanie musi być liczbą")
        if procent_skala < 0:
            raise ValueError("Oprocentowanie nie może być ujemne")

        self.kwota_kredytu = kwota_kredytu
        self.liczba_lat = liczba_lat
        self.procent_skala = procent_skala

        self.liczba_rat = liczba_lat * 12
        self.procent_miesieczny = procent_skala / 100 / 12

    def kapital(self, numer_raty):
        kapital = self.kwota_kredytu / self.liczba_rat
        return round(kapital, 2)

    def odsetki(self, numer_raty):
        pozostaly_kapital = self.kwota_kredytu - self.kapital(numer_raty) * (numer_raty - 1)
        odsetki = pozostaly_kapital * self.procent_miesieczny

        return round(odsetki, 2)

    def rata_malejaca(self, numer_raty):
        return round(self.odsetki(numer_raty) + self.kapital(numer_raty), 2)

    def rata_stala(self):
        r = self.procent_miesieczny
        n = self.liczba_rat
        K = self.kwota_kredytu
        if r > 0:
            rata = K*(r*((1+r)**n))/(((1+r)**n)-1)
        elif r == 0:
            rata = K/n

        return round(rata, 2)

    def harmonogram_malejacy(self):
        harmonogram = []
        pozostaly_kapital = self.kwota_kredytu

        for raty in range(1, self.liczba_rat + 1):
            if raty == self.liczba_rat:
                kapital_raty = round(pozostaly_kapital, 2)
            else:
                kapital_raty = round(self.kapital(raty), 2)

            odsetki_raty = round(pozostaly_kapital * self.procent_miesieczny, 2)
            pelna_rata = round(kapital_raty + odsetki_raty, 2)
            pozostaly_kapital = round(pozostaly_kapital - kapital_raty, 2)
            harmonogram.append([raty, kapital_raty, odsetki_raty, pelna_rata])

        return harmonogram

    def suma_odsetek(self):
        suma = 0
        harmonogram = self.harmonogram_malejacy()

        for odsetki_raty in harmonogram:
            suma += odsetki_raty[2]
        return suma

    def calkowity_koszt(self):
        return(self.suma_odsetek() + self.kwota_kredytu)

    def harmonogram_staly(self):
        harmonogram = []
        pozostaly_kapital = self.kwota_kredytu
        rata = self.rata_stala()

        for raty in range(1, self.liczba_rat + 1):
            odsetki_raty = round(pozostaly_kapital * self.procent_miesieczny, 2)

            if raty == self.liczba_rat:
                kapital_raty = round(pozostaly_kapital, 2)
                rata = round(kapital_raty + odsetki_raty, 2)
            else:
                kapital_raty = round(rata - odsetki_raty, 2)

            pozostaly_kapital = round(pozostaly_kapital - kapital_raty, 2)
            harmonogram.append([raty, kapital_raty, odsetki_raty, rata])
        return harmonogram

    def suma_odsetek_stalych(self):
        suma = 0
        harmonogram = self.harmonogram_staly()

        for odsetki_raty in harmonogram:
            suma += odsetki_raty[2]
        return round(suma, 2)

    def calkowity_koszt_staly(self):
        return (self.suma_odsetek_stalych() + self.kwota_kredytu)

    def porownanie_kredyt(self):
        return(self.calkowity_koszt_staly() - self.calkowity_koszt())

    def df_harmonogram_staly(self):
        harmonogram = self.harmonogram_staly()
        tabela_harmonogram = pd.DataFrame(harmonogram, columns=["Numer raty", "Kapitał", "Odsetki", "Rata całkowita"])
        tabela_harmonogram = tabela_harmonogram.set_index("Numer raty")
        return tabela_harmonogram

    def df_harmonogram_malejacy(self):
        harmonogram = self.harmonogram_malejacy()
        tabela_harmonogram = pd.DataFrame(harmonogram, columns=["Numer raty", "Kapitał", "Odsetki", "Rata całkowita"])
        tabela_harmonogram = tabela_harmonogram.set_index("Numer raty")
        return tabela_harmonogram

    def wykres_raty(self):
        staly = self.harmonogram_staly()
        malejacy = self.harmonogram_malejacy()
        numery_rat = [wiersz[0] for wiersz in staly]
        wysokosc_stalych = [wiersz[3] for wiersz in staly]
        wysokosc_malejacych = [wiersz[3] for wiersz in malejacy]
        plt.plot(numery_rat, wysokosc_stalych, label="Raty stałe")
        plt.plot(numery_rat, wysokosc_malejacych, label="Raty malejące")
        plt.title("Porównanie rat kredytu")
        plt.xlabel("Numer raty")
        plt.ylabel("Kwota raty (zł)")
        plt.legend()
        plt.grid(True)
        plt.show()

    def wykres_struktury_rat(self, typ_rat):
        if typ_rat == "stale":
            harmonogram = self.harmonogram_staly()
        elif typ_rat == "malejace":
            harmonogram = self.harmonogram_malejacy()
        else:
            raise ValueError("Nieprawidłowy typ rat")
        numer_rat = [wiersz[0] for wiersz in harmonogram]
        kapital = [wiersz[1] for wiersz in harmonogram]
        odsetki = [wiersz[2] for wiersz in harmonogram]
        plt.bar(numer_rat, kapital, label="Kapitał")
        plt.bar(numer_rat, odsetki, bottom=kapital, label="Odsetki")
        plt.title("Wykres struktury rat")
        plt.xlabel("Numer raty")
        plt.ylabel("Kwota raty (zł)")
        plt.legend()
        plt.grid(axis="y")
        plt.show()

    def wykres_kosztow(self):
        koszt_staly = self.calkowity_koszt_staly()
        koszt_malejacy = self.calkowity_koszt()
        typy_rat = ["Raty stałe", "Raty malejące"]
        koszty = [koszt_staly, koszt_malejacy]
        plt.bar(typy_rat, koszty, label="Koszty")
        plt.title("Wykres kosztów rat")
        plt.xlabel("Typ raty")
        plt.ylabel("Całkowity koszt kredytu (zł)")
        plt.legend()
        plt.grid(axis="y")
        plt.show()

    def eksport_csv(self, typ_rat):
        if typ_rat == "stale":
            tabela = self.df_harmonogram_staly()
        elif typ_rat == "malejace":
            tabela = self.df_harmonogram_malejacy()
        else:
            raise ValueError("Niepoprawny typ rat")

        tabela.to_csv(
            f"harmonogram_{typ_rat}.csv",
            sep=";",
            encoding="utf-8-sig"
        )




