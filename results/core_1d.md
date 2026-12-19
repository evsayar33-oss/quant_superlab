# Çekirdek çalışma — 1d

Sabit ayarlı 6 kural × 3 portföy = **18 deneme** (ayar taraması yok). Kabul kuralları sonuçlardan önce yazıldı (`config/core.yaml`): her ileri pencerede aynı varlığın al-tutuna göre düşüş ≥ 1/3 az, Sharpe en fazla 0.10 düşük, getiri pozitif.

## BTC

| Kural | Tüm geçmiş $1000 → | Yıllık | Sharpe | Maks. düşüş | 2022-10 → $ | 2023-10 → $ | 2024-10 → $ | 2022-10 DD | 2023-10 DD | 2024-10 DD | Onay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Al-tut | 3,946 | +17% | 0.57 | -81% | 2,704 | 1,861 | 784 | -58% | -58% | -58% | – |
| Volatilite hedefi %40 | 3,926 | +17% | 0.58 | -65% | 2,254 | 1,737 | 746 | -56% | -56% | -56% | ❌ |
| Trend (SMA200) | 10,121 | +30% | 0.83 | -64% | 3,008 | 2,308 | 1,184 | -32% | -32% | -32% | ✅ |
| Zaman serisi momentumu (30/90/180g) | 10,442 | +30% | 0.87 | -51% | 2,915 | 2,425 | 1,290 | -26% | -26% | -26% | ✅ |
| Momentum + vol hedefi | 6,496 | +23% | 0.91 | -39% | 2,458 | 2,256 | 1,211 | -25% | -25% | -25% | ✅ |
| SMA200 + momentum + vol hedefi | 6,681 | +24% | 0.86 | -45% | 2,657 | 2,274 | 1,193 | -25% | -25% | -25% | ✅ |

## ETH

| Kural | Tüm geçmiş $1000 → | Yıllık | Sharpe | Maks. düşüş | 2022-10 → $ | 2023-10 → $ | 2024-10 → $ | 2022-10 DD | 2023-10 DD | 2024-10 DD | Onay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Al-tut | 2,136 | +9% | 0.53 | -94% | 1,213 | 1,032 | 620 | -68% | -68% | -68% | – |
| Volatilite hedefi %40 | 2,987 | +13% | 0.5 | -71% | 1,562 | 1,286 | 684 | -56% | -56% | -56% | ❌ |
| Trend (SMA200) | 15,575 | +36% | 0.83 | -74% | 2,046 | 1,726 | 1,034 | -42% | -42% | -42% | ✅ |
| Zaman serisi momentumu (30/90/180g) | 10,591 | +30% | 0.77 | -64% | 1,404 | 1,480 | 1,021 | -40% | -40% | -37% | ✅ |
| Momentum + vol hedefi | 6,289 | +23% | 0.87 | -31% | 1,450 | 1,483 | 943 | -31% | -31% | -31% | ❌ |
| SMA200 + momentum + vol hedefi | 9,493 | +29% | 0.98 | -38% | 1,943 | 1,726 | 999 | -31% | -31% | -31% | ❌ |

## BTC+ETH

| Kural | Tüm geçmiş $1000 → | Yıllık | Sharpe | Maks. düşüş | 2022-10 → $ | 2023-10 → $ | 2024-10 → $ | 2022-10 DD | 2023-10 DD | 2024-10 DD | Onay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Al-tut | 3,744 | +16% | 0.57 | -88% | 1,936 | 1,469 | 727 | -61% | -61% | -61% | – |
| Volatilite hedefi %40 | 3,684 | +16% | 0.56 | -63% | 1,936 | 1,535 | 726 | -56% | -56% | -56% | ❌ |
| Trend (SMA200) | 15,799 | +36% | 0.91 | -62% | 2,605 | 2,087 | 1,139 | -29% | -29% | -29% | ✅ |
| Zaman serisi momentumu (30/90/180g) | 12,344 | +33% | 0.88 | -56% | 2,099 | 1,956 | 1,170 | -30% | -30% | -30% | ✅ |
| Momentum + vol hedefi | 6,709 | +24% | 0.96 | -35% | 1,928 | 1,863 | 1,079 | -27% | -27% | -27% | ✅ |
| SMA200 + momentum + vol hedefi | 8,504 | +27% | 1.01 | -38% | 2,339 | 2,034 | 1,109 | -24% | -24% | -24% | ✅ |

## Zayıf yönler

- Kurallar literatürden; ama kriptoda bu literatür kısa (2014 sonrası). Ayarlar (200 gün, 30/90/180 gün, %40) standart değerlerdir, kriptoya göre seçilmedi.
- Sadece BTC/ETH: alt-coin getirisi yok; buna karşılık survivorship riski çok düşük.
- Spot varsayımı: perp ile yapılırsa funding maliyeti eklenir.
- Üç ileri pencere iç içedir (2022 penceresi 2023 ve 2024'ü de içerir); bağımsız üç test değildir.