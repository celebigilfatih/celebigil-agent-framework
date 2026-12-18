# CAF 1.4.0 doğrulama kapsamı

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
