# quant_superlab — tek repo, tek test sırası

Bu repo üç projeyi birleştirir:

| Klasör | Kaynak | Görev |
|---|---|---|
| `/` (kök: `lab/`, `config/`, `hypotheses/`, `decisions/`, `run.py`) | [quant_lab](https://github.com/evsayar33-oss/quant_lab) | **Karar merkezi.** 68 kural, 47 ağırlık stratejisi, 60+ indikatör, karar kapısı, arena, zaman makinesi, sentez (H072), varlık kitabı (H073), çekirdek kural (H074), öğrenen model (H076). |
| `ict/` | [islem_onerisi_alarmi](https://github.com/evsayar33-oss/islem_onerisi_alarmi) | **ICT/SMC laboratuvarı.** FVG, OB, BB, MB, RB, PB, VB blokları, çoklu zaman dilimi konfluens, kilitli 2 yıl, Stage A–D. |
| `terminal/` | [OpenTerminal](https://github.com/ErTasselli/OpenTerminal) (MIT) | **Veri terminali.** Ücretsiz veri sağlayıcıları, grafik, tarayıcı, makro, takvim. Yeni: `/api/lab` ve "RESEARCH LAB" paneli lab kararlarını ve raporlarını gösterir. |
| `bots/core3_bot/` | bu çalışma | Bitget spot botu (H054 kuralı; SOL için H075 bekleniyor). |

İşlem ve para yönetimi kuralları: [`docs/ISLEM_KURALLARI.md`](docs/ISLEM_KURALLARI.md). Sonuçlar ve dürüst özet: [`SENTEZ_RAPORU.md`](SENTEZ_RAPORU.md), [`VARLIK_STRATEJI_KITABI.md`](VARLIK_STRATEJI_KITABI.md).
Bugüne kadar karar kapısından geçen tek kural ailesi: H052/H054 (BTC+ETH trend + oynaklık hedefi).

## Zorunlu test sırası

Her yeni fikir aynı sırayla geçer. Atlanan adım = karar yok. Ayrıntı: [`PIPELINE.md`](PIPELINE.md).

1. **Ön kayıt** — kabul kuralı, deneme sayısı, alt dönemler sonuçlardan önce yazılır ve commit edilir.
2. **Veri** — ücretsiz kaynak, ileriye bakma yok, survivorship notu.
3. **Keşif** — sadece kilitli dönemden önceki veri; 2x maliyet; plato; 1 bar gecikme.
4. **Şans testi** — DSR (tüm denemeler sayılır), PBO, Reality Check.
5. **Kilitli dönem** — son 2 yıl, bir kez okunur.
6. **Zaman makinesi** — aynı seçim geçmiş kesimlerde tekrarlanır (en az 2/3 içeride).
7. **Karar kapısı** — `python run.py --hypothesis Hxxx` → `decisions/registry.json`.
8. **İleri kayıt** — arena / paper / live tracking; bozulan strateji DEGRADED olur.
9. **Bot** — sadece ACCEPT. `lab/client.py` → `approved()`.

OOS risk raporu ayrıca ardışık piyasa kümelerini koruyan stationary-block yol stresi üretir. Bu stres; ek maliyet, kayma/sağlayıcı gecikmesi ve kötü düşüş dağılımını ölçer. Eski işlem-sırası permütasyonu yalnız sıralama kaynaklı düşüş tanısı olarak tutulur; terminal getiri belirsizliği kanıtı sayılmaz ve yeni stres sonucu tek başına ACCEPT vermez.

## Hızlı başlangıç

```bash
pip install -r requirements.txt
python tests/test_core.py                 # lab testleri
(cd ict && python -m pytest -q)           # ICT lab testleri
cd terminal && npm install && npm test    # terminal testleri
npm run dev                               # terminal: http://localhost:3000, API: :4000 (/api/lab/registry)
```

## Kurallar

`CLAUDE.md` ve `AGENTS.md` geçerlidir: kapı eşikleri gevşetilmez, her fikir yeni hipotez id alır, veri ve araçlar ücretsizdir.
Eski quant_lab belgesi: [`docs/QUANT_LAB.md`](docs/QUANT_LAB.md). ICT belgesi: [`ict/README.md`](ict/README.md).

## Araştırma Kapsamı ve Kontrol Alanı

- `lab/candidates.py`: 1.500 sabit rastgele seçim kaldırıldı; konfigüre edilen ilk aşama gridinin tüm hücreleri listelenir. Staged hard qualification ve nested OOS değişmedi.
- `lab/screen.py`: `short_history_research`, `stage2.research_trials`, `stage2.planned_trials`. Kısa geçmişli varlıkların ayrı betimsel taraması ve tek başına yeterli olmayan kuralların filtre/çıkış/çift doğrulama testleri. Merkez parametreli çift taraması tam çok boyutlu yüksek dereceli kataloğun yerine geçmez.
- `validation.GATE`, zaman makinesi, nested OOS, PBO/DSR, maliyet, PAPER/LIVE ve ACCEPT kuralları değişmedi.

### Tam çok boyutlu araştırma — bağımsız ileri test

- `lab/full_grid.py`: konfigüre edilen tüm birincil ve doğrulama parametre noktalarını, doğrulamasız seçeneği, zaman pencerelerini, filtreleri, çıkışları ve pozisyon büyüklüklerini ayrı rank olarak tanımlar. Sayı = P × (1 + C × W) × F × E × S; her varlık, zaman dilimi ve yön ayrı kapsamdır. Karışık tabanlı indeks ve aralarında asal adım ile her rank bir kez ziyaret edilir; rastgele örnekleme veya performansa göre ön eleme yoktur.
- Bugünkü 592 × 1.777 × 6 × 7 × 6 = 265.099.968 tanım/varlık/yön/zaman dilimi; 35 varlık ve 6 kapsam için toplam 55.670.993.280 tanım. Bu sayı kayıtlı tanım sayısıdır, bitmiş backtest veya doğrulanmış strateji sayısı değildir. Konfigürasyon değişirse sayı yeniden hesaplanır.
- [Exact full grid research](../../actions/workflows/full_grid_research.yml) her gün ve ilgili main güncellemelerinde çalışır. [Bağımsız evidence dalı](../../tree/research/full-grid-evidence/evidence/full_grid): `catalog.json` ön kayıt (motor, maliyet, parametre hash'i); `progress.json` sayaçlar ve bekleyen kaynaklar; `receipts-*.jsonl` gerçek işlem motoru sonuçları, 1x/2x maliyet, tarihsel ve ileri sonuçları ayrı; `_shared_native/` değişmez gerçek kaynak girdileri ve ardışık delta arşivi. Sınırlı çalışma süresi sadece bir sonraki çalışmaya devam etmek içindir, katalogdan rank silmez.
- Eksik mum, düzeltme, kısa geçmiş ve sağlayıcı kesintisi ayrı bekleme/bütünlük durumu olarak kaydedilir. Veri sağlayıcısının tarihsel düzeltmesi eski epoch'u mühürler, yeni ileri kayıt açar. İleri sonuç yalnız ön kayıt sonrasındaki kapanmış gerçek mumlardan hesaplanır; yetersiz ileri gözlem başarısızlık veya sıfır getiri gibi gösterilmez.
- Bu katman yalnız araştırmadır; strateji seçmez, emir üretmez, `decisions/registry.json` yazmaz. Mevcut ACCEPT, nested OOS, DSR/PBO, zaman makinesi ve PAPER/LIVE kuralları değişmez.

### Ortak araştırma kapsamı ve bağımsız yeni denemeler

- Native mesh artık temel_eaverse dahil 11 işlem/araştırma projesini kapsar. `research_scope.json`: teknik, temel/olay, hesaplama, yön, işlem kuralı, sentez, bağımsız doğrulama ve kapasite boyutları. Kaynak kod bulunması tamamlanmış deney değildir; eksik veri/uygulama açıkça belirtilir.
- Exact full grid iş akışındaki ek `native_challenger_grid_v1` hattı: 6 teknik parametre grubu, 3 hesaplama penceresi, 6 matematiksel özellik tekil/çift doğrulama, 3 eşik, 3 yön, 2 çıkış = 6.804 tasarım/varlık/zaman dilimi. Özgün engine, 1×/2× işlem masrafları. Retrospektif araştırma; ayrı prospective ve Time machine geçmeden kabul yok.
- Tam Kartezyen ürün belleğe veya Git'e yazılmaz: rank cursor + küçük sonuç özetleri; detaylı ölçümler Actions artifact'ında, mevcut guardian kanıt arşivinde; ham kaynak paneli tekrarlanmaz. Veri olmayan varlıkların rank'ı ilerlemez.
- Mevcut full-grid, PAPER ve kabul kayıtları değişmez. Sonuç `NO_ORDERS`; hiçbir yeni strateji otomatik devreye alınmaz.

### Kalıcı strateji ve kanıt kütüphanesi (araştırma, emir yok)

- [Canlı kaynak kataloğu](../../tree/research/strategy-evidence-index/evidence/strategy_library): kamuya açık 11 proje için commit/Git blob kimliği, arşiv konumu, eksik kaynak ve kapasite eğilimleri; US F1 özel repo olduğu için kamuya açık indekse alınmaz.
- Temel İşlem: kaynak dalındaki günlük sıkıştırılmış araştırma raporları, ilk pozitif aday işaretçileri, kapsam ve mühürlü ileri test özeti de salt okunur aranabilir. Ham mum/işlem verisi kopyalanmaz; bu bağlantı ACCEPT veya PAPER/LIVE izni değildir.
- [Strategy evidence library](../../actions/workflows/strategy_evidence_library.yml): `search`, repo, arama kelimeleri, tam strateji/rule ID, Eaverse asset, `positive`, `deep`. Sonuçta kesin kaynak konumu, kayıt yolu, hash, özgün metrikler ve varsa arşivden doğrulanmış tam strateji tanımı yer alır. Eaverse eski teknik/olay kayıtlarını SQLite+SHA arşivinden; EAR V18 karma gzip/raw hash zincirini ardışık okur.
- Bir sonuç veya pozitif metrik ACCEPT değildir. Eski kayıtlar yeniden yazılmaz. Eksik/ertelenmiş kaynaklar sıfır sonuç sayılmaz. `results_truncated` daha çok eşleşme olduğunu bildirir; dar sorgu ile yeniden aranabilir. Ortak indeks yalnız konumları ve küçük ölçüm geçmişini saklar; ayrıntı yerel sorguda okunur; arama artifact'ı tarihin tek kopyası değildir.
- Özel repo, yetkili checkout içinde `python -m research.portfolio_qualification.strategy_library local-search --repo us_f1_bot --root /path/to/private/checkout --out results.json` ile yerel ve ağsız sorgulanabilir; sonuçları public repo'ya yüklemeyin.
- Kapasite uyarı tahmini: son 14 gerçek ölçüm, Theil–Sen medyan büyüme ve son hızlı artıştan muhafazakâr tahmin. Tahmin mutlak garanti değildir; uyarı öncesi kayıpsız bölümleme veya çalışan indeks üzerinde iyileştirme yapılır. Ücretli limit değişikliği yapmaz.

- Guardian tarafından daha önce doğrulanmış Actions artifact ZIP + JSON makbuzları da günlük katalogda listelenir; ZIP verisi Git'e kopyalanmaz. `archive=true, deep=false` makbuzları; `archive_id` belirli özgün arşiv içindeki desteklenen kayıtları SHA-256 ve ZIP CRC kontrolüyle sorgular. Arşivlenmeden süresi dolan sonuçlar bulunmuş sayılmaz. Büyük/okunamayan üyeler açıkça ertelenir.

### Kaynak-duyarlı araştırma döngüsü

- Exact full grid mevcut günlük koşuda her zaman dilimi için gerçek paneli bir kez yükler; full grid, factor expansion ve challenger aynı kaynak anını kullanır. Eski katalog kimlikleri, ilerleme imleçleri, makbuzlar, maliyet ve karar kapıları değişmez.
- Güncel ve eksiksiz Guardian ölçümü + ölçülen RAM/disk marjı varsa toplam en fazla 360 saniye ek grid bütçesi, geride kalan kapsamların doğrulanmış ziyaret sayısına göre dağıtılır. Her kapsamın önceki 60 saniyesi korunur; kapsam başına en fazla 180 saniye. Faktör/challenger bütçesi de ölçüme bağlı olarak 15→30 saniye olur. Eksik/eski Guardian veya yetersiz marjda önceki bütçe korunur; kritik fiziksel baskıda çalışma kanıtı korunarak açık hata verilir.
- [Gerçek çalışma maliyeti ve kapsam makbuzu](../../blob/research/full-grid-evidence/evidence/full_grid/research-cycle-latest.json): veri yükleme sayısı, ayrılan süre, tamamlanan yeni ve tekrarlanan deneyler, kaynak durumu, gerçek zaman ve kaynak ölçümü. Başarı ya da PAPER/LIVE kabulü değildir; ücretli limit veya ilave zamanlayıcı açılmaz.
- Full grid kaynak önbelleği en fazla iki UTC günde bir yeni değişmiş nesne kaydeder. Restorasyon öneki aynı kalır; her koşuda `LAB_CACHE_HOURS=0` ile gerçek tazelik kontrolü ve veri yenilemesi devam eder. Başarılı kanıt yayınından sonra yalnız aynı kapsamın SHA-256 ile byte-identical içerik kopyası atlanır; eksik veya değişik içerikte normal kayıt yolu açıktır. Aktif Arena/PAPER önbellek takvimi değişmez. Hiçbir mevcut Git/kanıt/cache nesnesi silinmez.
- [Guardian kapasite kaydı](../../blob/ops-health/repository-health.json) `cache_inventory` alanında önbellek ailelerinin gerçek byte ve nesne sayısını, bağımsız kullanım ölçümüyle farkını gösterir. Boyut eşitliği veri eşitliği değildir; sonraki iyileştirmeler ölçümle seçilir.

### Arena kayıpsız ortak önbellek

- Altı ayrı PAPER/araştırma kapsamı ve eski tazelik (`LAB_CACHE_HOURS=0`), strateji, imleç ve kabul kuralları değişmez. Her kapsam kendi günlük pointer kaydını tutar. Yalnız aynı zaman diliminde **tam SHA-256 ağacı** eşit olan cache içerikleri bir ortak immutable nesne kullanır; farklı geçmişler ayrı anahtarlarda kalır.
- Pointer yalnız içerik nesnesi bulunduğunda yazılır. Restorasyonda tüm dosya yolları, modları ve byte digest yeniden doğrulanır; bozuk/eksik pointer veya içerik eski kapsam cache yoluna geri döner. Cache yayın hatası PAPER kanıtını durdurmaz. Eski remote cache, Git ve kanıt silinmez. GitHub'ın normal cache tahliyesi ile eski nesneler zamanla ayrılır.
- `Arena cache integrity (NO TRADING)` branch ve PR üzerinde küçük izole gerçek cache servisi gidiş-dönüş testini; ana dalda mevcut altı kapsamın gerçek seed cache'lerinin doğrulanmış yayın/geri yüklemesini gerçekleştirir. Yeni PAPER çalışması veya zamanlayıcı oluşturmaz.

### Arena kayıpsız artımlı önbellek (4 Aralık 2026)

- Gerçek iki tarihi Arena koşusundan 12 cache nesnesi, 30 Zstandard patch karşılaştırması: [kanıt ve SHA-256 ölçümleri](audits/capacity/arena-delta-20261204.json), [GitHub ölçüm koşusu](https://github.com/evsayar33-oss/quant_superlab/actions/runs/47380270087). Aynı kapsamın sonraki altı tam arşivi 198769621 B, byte-identical olarak geri yüklenen altı patch toplamı 117907 B; 99.94% snapshot-only azaltım. Bu hesap kotası/faturalandırması veya gerçekleşmiş toplam tasarruf DEĞİLDİR.
- V2 scope pointer immutable V1 tabanını ve doğrulanmış delta nesnesini SHA-256 ile bağlar. Tam path/file mode/bytes doğrulanmadan hiçbir cache hedefi kurulmaz. Aynı timeframe'de ortak taban, ayrı yönlere ait hedefleri değiştirmeden kullanılır; değişmemiş veri yalnız küçük pointer gerektirir. Başlangıçta iki timeframe tabanı kullanılır. Patch fazla büyükse (tam sıkıştırılmış hedefin %50'sinden küçük değilse), süre/bellek/disk sınırı aşılırsa, baz/patch yoksa veya doğrulama başarısızsa V1 ve orijinal legacy yol çalışır. Daha yeni tam snapshot varsa eski delta tercih edilmez. En geç 7 UTC günde tam tabana geri dönüş, diğer native workflow'ların eski restore önekleri için yakın tarihli tam seed tutar; güncel hedef, veri ve arşiv kaybı olmaz.
- İlk tam tabanlar yeni veri kaybını önlemek için tutulur; uzaktan cache/kanıt silinmez. Cache yalnızca araştırma hızlandırıcısıdır: `LAB_CACHE_HOURS=0`, altı PAPER kapsamı, veri tazeliği, zamanlayıcı, karar kapıları ve kanıt yayın sırası değişmez. V2 delta yazımı yalnız evidence persist başarılı olduktan sonra mümkündür.
- `Arena lossless delta integrity (NO TRADING)`: branch/PR gerçek cache servisi üzerinden iki ardışık nesli ve eksik patch durumunda tam fallback'i test eder; ana dalda altı gerçek kapsamı iki tabandan geri yükleyerek doğrular. `Arena cache delta measurement (NO TRADING)` manuel, iki açık tarihsel run ID ile tekrar çalışabilir; yeni planlı ağır koşu yoktur. Guardian v2 patch/pointer ailelerini ayrı ölçer.

- Ana dal gerçek migration 47382718330: 4/6 scope exact geri yükleme, 1d-long/short daha büyük target penceresi yüzünden güvenli tam fallback. Düzeltme: Zstandard patch modunda küçük referans boyutuna yanlış sınır koyan CLI `-M` yerine 3 GiB süreç RAM / 576 MiB output sınırı ve en fazla 1 GiB decoder window; growing-target regresyon testi.
- Cache servisinin kayıt/okuma görünürlük gecikmesi için tam anahtar ile en fazla üç sorgu (2 ve 5 saniyelik sınırlı bekleme); doğrulanmamış payload/pointer başarı sayılmaz, eski fallback korunur.
