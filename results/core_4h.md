# Çekirdek çalışma — 4h

Sabit ayarlı 6 kural × 3 portföy = **18 deneme** (ayar taraması yok). Kabul kuralları sonuçlardan önce yazıldı (`config/core.yaml`): her ileri pencerede aynı varlığın al-tutuna göre düşüş ≥ 1/3 az, Sharpe en fazla 0.10 düşük, getiri pozitif.

## BTC

| Kural | Tüm geçmiş $1000 → | Yıllık | Sharpe | Maks. düşüş | 2022-10 → $ | 2023-10 → $ | 2024-10 → $ | 2022-10 DD | 2023-10 DD | 2024-10 DD | Onay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Al-tut | 3,877 | +16% | 0.56 | -81% | 2,712 | 1,841 | 770 | -59% | -59% | -59% | – |
| Volatilite hedefi %40 | 4,992 | +20% | 0.65 | -66% | 2,376 | 1,752 | 769 | -56% | -56% | -56% | ❌ |
| Trend (SMA200) | 12,728 | +33% | 0.89 | -63% | 3,241 | 2,499 | 1,221 | -37% | -37% | -37% | ✅ |
| Zaman serisi momentumu (30/90/180g) | 10,720 | +30% | 0.88 | -55% | 3,046 | 2,438 | 1,283 | -26% | -26% | -26% | ✅ |
| Momentum + vol hedefi | 8,145 | +26% | 1.03 | -37% | 2,734 | 2,369 | 1,259 | -23% | -23% | -23% | ✅ |
| SMA200 + momentum + vol hedefi | 9,752 | +29% | 1.04 | -41% | 3,020 | 2,518 | 1,253 | -30% | -30% | -30% | ✅ |

## ETH

| Kural | Tüm geçmiş $1000 → | Yıllık | Sharpe | Maks. düşüş | 2022-10 → $ | 2023-10 → $ | 2024-10 → $ | 2022-10 DD | 2023-10 DD | 2024-10 DD | Onay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Al-tut | 2,162 | +9% | 0.52 | -94% | 1,221 | 1,000 | 602 | -68% | -68% | -68% | – |
| Volatilite hedefi %40 | 2,331 | +10% | 0.44 | -72% | 1,428 | 1,172 | 684 | -60% | -60% | -60% | ❌ |
| Trend (SMA200) | 25,331 | +44% | 0.94 | -59% | 1,791 | 1,481 | 948 | -41% | -41% | -41% | ❌ |
| Zaman serisi momentumu (30/90/180g) | 15,716 | +36% | 0.86 | -55% | 1,444 | 1,531 | 980 | -40% | -40% | -40% | ❌ |
| Momentum + vol hedefi | 6,781 | +24% | 0.92 | -32% | 1,469 | 1,532 | 981 | -31% | -31% | -31% | ❌ |
| SMA200 + momentum + vol hedefi | 10,224 | +30% | 1.03 | -32% | 1,782 | 1,545 | 1,001 | -29% | -29% | -29% | ✅ |

## BTC+ETH

| Kural | Tüm geçmiş $1000 → | Yıllık | Sharpe | Maks. düşüş | 2022-10 → $ | 2023-10 → $ | 2024-10 → $ | 2022-10 DD | 2023-10 DD | 2024-10 DD | Onay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Al-tut | 3,703 | +16% | 0.56 | -88% | 1,935 | 1,432 | 709 | -63% | -63% | -63% | – |
| Volatilite hedefi %40 | 3,659 | +16% | 0.57 | -65% | 1,895 | 1,468 | 737 | -57% | -57% | -57% | ❌ |
| Trend (SMA200) | 21,504 | +41% | 1.0 | -57% | 2,522 | 2,005 | 1,109 | -32% | -32% | -32% | ✅ |
| Zaman serisi momentumu (30/90/180g) | 14,919 | +35% | 0.94 | -52% | 2,170 | 1,990 | 1,143 | -32% | -32% | -32% | ✅ |
| Momentum + vol hedefi | 7,758 | +26% | 1.05 | -35% | 2,044 | 1,937 | 1,122 | -26% | -26% | -26% | ✅ |
| SMA200 + momentum + vol hedefi | 10,561 | +30% | 1.12 | -34% | 2,382 | 2,019 | 1,137 | -24% | -24% | -24% | ✅ |

## Zayıf yönler

- Kurallar literatürden; ama kriptoda bu literatür kısa (2014 sonrası). Ayarlar (200 gün, 30/90/180 gün, %40) standart değerlerdir, kriptoya göre seçilmedi.
- Sadece BTC/ETH: alt-coin getirisi yok; buna karşılık survivorship riski çok düşük.
- Spot varsayımı: perp ile yapılırsa funding maliyeti eklenir.
- Üç ileri pencere iç içedir (2022 penceresi 2023 ve 2024'ü de içerir); bağımsız üç test değildir.

## H052 varyantları (4 deneme, kabul kuralları önceden yazıldı)

Kabul: tüm geçmişte VE her ileri pencerede Sharpe temel kuraldan (H052) yüksek, maks. düşüş en fazla 5 puan derin. Karşılaştırma aynı zaman diliminde ve ortak dönemde; perp funding her ikisinde de düşüldü.

| Varyant | Sharpe (tüm) | Temel | Maks. düşüş | Temel | 2022-10 SR v/t | 2023-10 SR v/t | 2024-10 SR v/t | Onay |
|---|---|---|---|---|---|---|---|---|
| Daha fazla büyük coin (BTC, ETH, SOL, BNB, XRP) | 0.91 | 1.02 | -35% | -35% | 0.51/0.75 | 0.77/0.81 | 0.39/0.24 | ❌ |
| Düşüşte short (perp) | 0.93 | 1.02 | -46% | -35% | 0.67/0.75 | 0.81/0.81 | 0.49/0.24 | ❌ |
| İşlem yapmama bandı %10 | 1.04 | 1.02 | -35% | -35% | 0.78/0.75 | 0.84/0.81 | 0.28/0.24 | ✅ |
| 1h zaman dilimi | 0.91 | 1.02 | -37% | -35% | 0.67/0.75 | 0.75/0.81 | 0.31/0.24 | ❌ |

## H054 risk seviyeleri (kaldıraç yok; seçim kuralı önceden yazıldı)

Kural: tüm geçmişte ve her ileri pencerede maks. düşüş ≥ -40% kalan EN YÜKSEK hedef.

| Vol hedefi | $1000 → | Yıllık | Sharpe | Maks. düşüş | 2022-10 → $ / DD | 2023-10 → $ / DD | 2024-10 → $ / DD | Sınırda |
|---|---|---|---|---|---|---|---|---|
| %40 | 9,046 | +28% | 1.04 | -35% | 2,134 / -24% | 1,853 / -24% | 1,085 / -24% | ✅ |
| %60 | 12,395 | +33% | 0.96 | -47% | 2,179 / -32% | 1,829 / -32% | 1,055 / -32% | ❌ |
| %80 | 14,732 | +35% | 0.95 | -56% | 2,087 / -33% | 1,740 / -33% | 1,024 / -33% | ❌ |

**Seçilen:** %40

## Funding arbitrajı (spot long + perp short)

Veri (Binance, Bitget için vekil): {'BTCUSDT': ['2020-01-01', '2026-11-30'], 'ETHUSDT': ['2020-01-01', '2026-11-30']}

| Kural | $1000 → | Yıllık | Sharpe | Maks. düşüş | H054 ile korelasyon | 50/50 H054+arb Sharpe | H054 Sharpe | Onay |
|---|---|---|---|---|---|---|---|---|
| always_on | 1,543 | +6% | 10.33 | -0% | 0.082 | 1.3 | 1.09 | ✅ |
|  ↳ 2022-10 → | 1,153 | +4% | 15.55 | -0% | | 0.89 (DD -12%) | 0.77 (DD -23%) | |
|  ↳ 2023-10 → | 1,123 | +4% | 15.65 | -0% | | 0.94 (DD -12%) | 0.82 (DD -23%) | |
|  ↳ 2024-10 → | 1,054 | +3% | 17.48 | -0% | | 0.38 (DD -12%) | 0.28 (DD -23%) | |
| positive_only | 1,433 | +5% | 8.05 | -1% | 0.071 | 1.27 | 1.09 | ✅ |
|  ↳ 2022-10 → | 1,102 | +2% | 8.43 | -0% | | 0.85 (DD -12%) | 0.77 (DD -23%) | |
|  ↳ 2023-10 → | 1,084 | +3% | 8.92 | -0% | | 0.9 (DD -12%) | 0.82 (DD -23%) | |
|  ↳ 2024-10 → | 1,025 | +1% | 6.11 | -0% | | 0.33 (DD -12%) | 0.28 (DD -23%) | |

Sınırlar: spot–perp baz farkı ve Binance/Bitget farkı modellenmez; büyük yükselişte short perp için marjin eklemek gerekir.

## Boştaki nakitle funding arbitrajı (kriter: ileri dönemlerde en yüksek kâr)

H054'ün ortalama boştaki nakdi: %58. Kabul: her ileri pencerede H054'ten fazla kazanmalı, düşüşü en fazla 3 puan derin olmalı. Kabul edilenlerden ileri dönemlerde en çok kazanan seçilir.

| Seçenek | Tüm geçmiş → | Yıllık | Maks. düşüş | 2022-10 → | 2023-10 → | 2024-10 → | Onay |
|---|---|---|---|---|---|---|---|
| H054 tek başına | 7,065 | +33% | -26% | 2,134 | 1,849 | 1,087 | – |
| H054 + boştaki nakitle arbitraj (always_on) | 8,278 | +36% | -24% | 2,174 | 1,879 | 1,098 | ✅ |
| H054 + boştaki nakitle arbitraj (positive_only) | 8,010 | +35% | -26% | 2,146 | 1,865 | 1,092 | ✅ |

**Bot için seçilen:** `idle_always_on`