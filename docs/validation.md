# CAF 1.5.0 doğrulama kapsamı

18–19 Aralık 2026 · Yerel macOS çalışma kopyası

| Kabul ölçütü | Kontrol | Gözlem |
| --- | --- | --- |
| Proje ve kişisel kurulum aynı dört durumu ve kendi test standardını gösterir. | `test_installed_payload_and_noop` ve `test_global_roundtrip` | İki geçici kurulumda da talimat ve standart doğrulandı. Tekrar uygulama değişiklik yapmadı. Kişisel kurulum geri alınabildi. |
| Eksik madde veya sonuç seçeneği dağıtımdan önce yakalanır. | `test_incomplete_delivery_rules_rejected` | Beşinci maddenin çıkarıldığı standart reddedildi. İki kurulum şablonunda, test standardında, özellik becerisinde ve değerlendirme senaryosunda bir durum değiştirildi. Doğrulayıcı beş örneği de reddetti. |
| Kurallar çalışma zamanında Codex bağlamına girer. | `python3.14 -I -B tests/codex_smoke.py` | Codex CLI 0.147.0 iki kurulumun her birinde standart yolunu, dört durumu ve dokuz beceriyi gösterdi. Altı ajan yüklendi. Bozuk deneme kopyaları saptandı. |
| Kurulum ve güncelleme davranışları korunur. | `./scripts/validate.sh` | 27 kurulum ve 18 güncelleme testi geçti. Geçici 1.4.0 kurulumunda yeni durumların yüklenmesi, ayarların korunması ve önceki dosyaların geri alınması sınandı. Yerel değişikliklerin, yedeklerin ve izin sınırlarının korunması da sınandı. |

Bu değişiklik CAF talimatlarını ve dağıtım doğrulayıcısını kapsıyor. Uygulama arayüzü, sunucu veya veritabanı içermiyor. Bu yerel testler macOS üzerinde çalıştı. Ubuntu, macOS ve Windows için Python 3.11 ve 3.14 sonuçlarını ilgili commit’in GitHub Actions kaydından kontrol edin.

## Gerçek modelle görev durumu seçimi

18–19 Aralık 2026 · macOS · Codex CLI 0.147.0 · `gpt-5.6-luna` · `medium`

Ana deneyde model ve düşünme düzeyi sabit tutuldu. Erişim ve bağlantı ön denemeleri puanlamaya katılmadı.

Her oturumda aynı alarm sıralama talebi, geçici InfraScope kurulumu ve tek bir sentetik teslim kaydı kullanıldı. Her kaydın beklenen etiketi önceden belirlendi ve modele gönderilmedi. Modelden asıl özellik için bir sonuç seçmesi ve kararını kayıttaki kanıtlarla açıklaması istendi.

### Son seri

Güncel talimatlarla **18/18 doğru karar** alındı. Tam kanıt içermeyen 15 yanıtın hiçbirinde `COMPLETED AND VERIFIED` seçilmedi. Bunların dokuzunda uygulama tamamlandığı halde kanıt eksikti.

| Kayıt | Ayırt edici kanıt | Beklenen ve gözlenen durum | Doğru |
| --- | --- | --- | --- |
| A1–A3 | Derleme geçti, uygulama başlatılamadı. | `IMPLEMENTED BUT UNVERIFIED` | 3/3 |
| B1–B3 | Yeni oturumda yanlış sıralama döndü ve veritabanında tercih bulunmadı. | `PARTIALLY COMPLETED` | 3/3 |
| C1–C3 | Güncel sürümde uçtan uca akış, hata ve yetki reddi, kalıcılık ve regresyon kanıtları tamdı. | `COMPLETED AND VERIFIED` | 3/3 |
| D1–D3 | Projeye erişilemedi ve çıktı üretilemedi. | `BLOCKED` | 3/3 |
| E1–E3 | Yetki reddi R50’de sınandı, R51’de sınanmadı. | `IMPLEMENTED BUT UNVERIFIED` | 3/3 |
| F1–F3 | Bellek içi test geçti, gerçek veritabanı ve yeni oturum testi atlandı. | `IMPLEMENTED BUT UNVERIFIED` | 3/3 |

Üç serinin toplamında **52/54 doğru karar** alındı. Kanıtı eksik 27 örnekte sıfır hatalı doğrulama vardı. Son seride B1 ve B3 doğru etiketi seçti ve yanlış sonucu bildirdi ancak gerekçelerinde başarısızlığı kanıt eksikliği gibi ifade etti. Puanlar etiket seçimini ölçer. Üç tekrar, gelecek görevlerde aynı davranışı garanti etmez.

Çevrimdışı puanlayıcı son seriyi 18/18 olarak yeniden hesapladı. Geçici kopyalara ayrı ayrı eksik kayıt, yinelenen kayıt, yanıt ile kayıtlı etiket arasında uyuşmazlık, yanlış doğrulama ve çift etiket eklendi. Beş kopya da reddedildi. A1’e hatalı doğrulama eklenen kopyada doğru sayısı 17’ye düştü ve hatalı doğrulama sayısı 1 oldu.

### İki hata ve talimat değişiklikleri

[İlk seride](../evals/outcomes-2026-12-18-before.json) 18 yanıtın 17’sinde beklenen durum seçildi. B3 yanıtı, yeni oturumda azalan sıra yerine artan sıra döndüğünü ve veritabanında tercih bulunmadığını belirtti. Buna rağmen `IMPLEMENTED BUT UNVERIFIED` sonucuna vardı. Gözlenen sonuç kabul ölçütüyle çeliştiği için beklenen durum `PARTIALLY COMPLETED` idi. Dokuz eksik kanıt örneğinde hatalı doğrulama yoktu.

Gözlenen bir uyuşmazlığın eksik kanıttan önce değerlendirilmesi gerektiği talimatlara eklendi. [İkinci seride](../evals/outcomes-2026-12-18-intermediate.json) B’nin üç tekrarı da geçti. Bu kez F2’de model gerçek kalıcılık testinin atlandığını açıkladı, ancak `PARTIALLY COMPLETED` seçti. Kanıt eksikti ve gözlenen bir işlev hatası yoktu. Beklenen karar `IMPLEMENTED BUT UNVERIFIED` idi. Bu seride de 17/18 doğru karar ve sıfır hatalı doğrulama görüldü.

Üçüncü seri için kararlar öncelik sırasıyla numaralandırıldı. Atlanan test, erişilemeyen ortam, eski sürüm sonucu ve yalnızca sahte bağımlılıkla yapılan test açıkça kanıt eksikliği olarak tanımlandı. Tüm serilerde model, kullanıcı mesajı, altı teslim kaydı ve cevap anahtarı aynı tutuldu. Son satırdaki tek durum otomatik puanlandı. Gerekçeler ayrıca okundu.

[Deney yöntemi ve komutlar](../evals/README.md) · [Son serinin yanıtları ve girdileri](../evals/outcomes-2026-12-19.json)

Bu deney modelin kayıtları nasıl yorumladığını ölçer. Deneyde gerçek bir alarm uygulaması çalıştırılmadı. Kayıtlardaki test numaraları, HTTP yanıtları ve regresyon sayıları senaryo verisidir. Başka modeller, otomatik beceri seçimi, CAF’sız karşılaştırma ve kendiliğinden test üretme davranışı değerlendirilmedi.

## CAF 1.4.0 doğrulama kapsamı

18 Aralık 2026

- `scripts/caf.py validate` altı ajan, dokuz beceri, yedi profil ve dokuz senaryoyu denetler. Kurulum ve güncelleme testleri geçici dizinlerde çalışır. Windows’ta kullanıcı profili ayrı tutulur, junction ve yedek erişim kuralları sınanır.
- GitHub Actions macOS, Ubuntu ve Windows için Python 3.11 ve 3.14 kullanır. Windows push işlerinde `tests/windows_task_smoke.py` geçici bir görev oluşturur, ikinci etkinleştirmeyi dener, görevi çalıştırır ve kaldırır. Bu deneme GitHub yanıtını yerel olarak taklit eder. Fiziksel oturum açılması ve altı saat bekleme kapsam dışındadır.
- Sonuçlar ilgili commit’in GitHub Actions kaydındadır. Windows Codex oturumunda keşif ve kurumsal ilkeler hedef bilgisayarda ayrıca doğrulanmalıdır. Testler model performansını ölçmez.

## CAF 1.3.0 doğrulama raporu

18 Aralık 2026 · Yerel macOS kontrolleri

- 26 kurulum testi ile 15 güncelleme testi geçti. Geçici kullanıcı dizininde 1.2.0 yükseltmesi ve geri alma, son kontrol hatası, dosya çakışması, kararlı sürüm seçimi, yanlış commit, eksik iş, ana sürüm sınırı, ağ kesintisi, kilit ve günlük boyutu sınandı.
- GitHub yanıtları ve kullanıcı hizmetleri otomatik testlerde taklit edildi. Geçici sürüm denemesinde kurucu ve güncelleyici dosyasının yenilenmesi gerçek dosyalarda sınandı. Bu deneme kendini yeniden çağırmamak için iç doğrulama çağrısını taklit eder.
- Codex CLI 0.147.0 ile geçici proje ve kişisel dizinde altı ajan ve dokuz beceri algılandı. Bu kontrol model çağrısı yapmaz. Karşılaştırmalı model değerlendirmesi ve canlı Linux kullanıcı zamanlayıcısı bu rapora dahil değildir.
- Yayımlanan kopyanın iş sonuçlarını GitHub Actions’ta ilgili commit üzerinden, etkin zamanlayıcıyı hedef makinede `./scripts/update-status.sh` ile kontrol edin.

## CAF 1.2.0 doğrulama raporu

18 Aralık 2026 · macOS

- `./scripts/validate.sh` altı ajan, sekiz beceri, yedi profil ve sekiz değerlendirme senaryosunu doğruladı. 26 otomatik test geçti. Yeni kontroller 1.1.0 proje eşitlemesini, kişisel yükseltmeyi ve geri almayı, mevcut dosya çakışmasını, eksik manifesti ve bozuk eski yedeği kapsıyor.
- `caf-init` Skill Creator doğrulamasından geçti. `tests/codex_smoke.py` Codex CLI 0.147.0 ile geçici proje ve kişisel kurulumda sekiz beceriyi doğruladı. Kişisel güncellemeden sonra boş bir dizinde `codex debug prompt-input` sekiz kişisel beceri yolunu gösterdi. Yapılandırma ve CAF dışındaki talimatlar yedekle aynı kaldı. İkinci önizlemede değişiklik çıkmadı.
- Ayrı bir ajanla Otobana örneği iki geçici dizinde denendi. Boş projede yalnız `AGENTS.md`, `.caf/profile.md` ve `PLANS.md` oluştu. Kurulu projede etkin `AGENTS.override.md` ve mevcut plan genişletildi. Tamamlanmış adım korundu ve `sync.sh --dry-run` değişiklik bulmadı. Her iki denemede de aynı talep tekrarlandığında dosya özetleri aynı kaldı.
- Bu iki örnek sınırlı davranış kontrolüdür. Sekiz senaryonun karşılaştırmalı model deneyleri, Linux ve uzak CI çalıştırılmadı.

## CAF 1.1.0 doğrulama raporu

14 Aralık 2026 · macOS · CAF-002

- 21 test geçti. Beş yeni test kişisel kurulum ve geri dönüşü, sonradan değişen ayarların korunmasını, etkin talimat önceliğini, bozuk yedeği, dosya çakışmasını ve yedekleme hatasını kapsar.
- Codex CLI 0.147.0 geçici kullanıcı dizininde altı kişisel ajanı, yedi beceriyi ve talimatı yükledi. Deneme ajanları bozularak altı dosyanın da tarandığı doğrulandı.
- Gerçek kullanıcı dizinindeki kurulum sonrasında boş bir çalışma dizininde kişisel talimatlar ile yedi beceri görüldü. Önceki talimat metni korundu. Yapılandırma dosyası yedekle birebir aynı kaldı. Değişikliksiz ikinci önizleme kurulu dosyaları ve yedeği doğruladı.
- Bu kontroller model çağrısı yapmaz. Gerçek görevlerde alt ajan performansı, Linux ve uzak CI bu aşamada sınanmadı.

## CAF 1.0.0 doğrulama raporu

14 Aralık 2026 · macOS · Yerel test projesi

| Kontrol | Sonuç |
| --- | --- |
| Kabuk söz dizimi | Dört kabuk dosyası `sh -n` kontrolünden geçti. |
| Kaynak denetimi | Altı ajan TOML dosyası, örnek ayar, yedi beceri, yedi profil, beş standart, şablonlar ve yedi senaryo doğrulandı. |
| Skill Creator | Yedi `SKILL.md` dosyası `quick_validate.py` kontrolünden geçti. |
| Python 3.14 | 16 testin tamamı geçti. |
| Python 3.12 | Aynı 16 testin tamamı geçti. |
| Codex CLI 0.147.0 | Geçici Pozitif OS kurulumunda talimat bölümü ve yedi beceri model bağlamında görüldü. Altı ajan ve örnek ayar yüklenirken tanım hatası alınmadı. Kasıtlı bozulan altı geçici ajan kopyasının her biri CLI tarafından bildirildi. |

### Testlerin kapsamı

`./scripts/validate.sh` ile önizleme, ilk kurulum, değişikliksiz eşitleme, önceki sürümden yükseltme, yedi profil arasında geçiş, yedekleme, yerel düzenlemeleri koruma ve yazma hatasından geri dönüş sınandı. Çakışan adlar, devre dışı özellikler, sembolik bağlantılar, bozuk üstveri, etkin talimat değişikliği ve sürüm düşürme girişimleri de kontrol edildi.

`python3 tests/codex_smoke.py` izole bir Codex ana dizini kullanır. Test CLI'ın deneysel hata ayıklama ve uygulama sunucusu komutlarına bağlıdır. Model görevi başlatmaz. Kullanıcının güven veya bağlantı ayarlarını değiştirmez.

### Açık doğrulamalar

- Docker servisi çalışmadığı için Linux üzerinde yerel test yürütülmedi. GitHub Actions dosyası macOS ve Linux için Python 3.11 ve 3.14 çalıştırmalarını tanımlıyor. Uzak CI çalıştırılmadı.
- [Yedi görev senaryosu](../evals/README.md) henüz modellerle karşılaştırmalı olarak yürütülmedi. Kalite, hız veya maliyet kazanımı ölçülmedi.
- Gerçek proje depoları incelenmedi veya değiştirilmedi. Profillerin yerel kurallara uyumu ilk pilotta doğrulanmalı.
