# CAF kişisel güncellemeleri

1.3.0 sürümünde zamanlayıcı isteğe bağlıdır. [Yeni bilgisayarda kurulumu](GitHub-Kurulum-Promptu.md) bir kez tamamlayın. CAF deposu kapalıyken ve Codex çalışmıyorken de kullanıcı oturumundaki zamanlayıcı çalışır. Otomatik işlem model çağrısı yapmaz. Proje kopyaları ve geliştirme klasörü aynı kalır.

## Kullanım

Codex’te `$caf-update Güncellemeyi yalnızca kontrol et.` veya `$caf-update Uygun kararlı sürümü yükle.` yazın. Zamanlayıcı ayrı bir tercihtir. Aşağıdaki komutları CAF kaynak klasöründe çalıştırabilirsiniz.

| Komut | İşlev |
| --- | --- |
| `./scripts/update.sh --verify-release` | Kaynak sürümü, etiket, commit ve CI sonuçlarını karşılaştırır. |
| `./scripts/update.sh --dry-run` | Yeni sürüm varsa indirir, geçici dizinde doğrular ve kurulumu önizler. |
| `./scripts/update.sh --apply` | Uygun güncellemeyi yedekli olarak kurar. |
| `./scripts/enable-auto-update.sh` | Oturum başlangıcı ve altı saatlik kontrolü açar. |
| `./scripts/auto-update.sh` | Zamanlanmış işlemi bir defa çalıştırır. Uygun sürümü kurabilir. |
| `./scripts/update-status.sh` | Zamanlayıcı, son kayıt, sürüm ve yedek yolunu gösterir. |
| `./scripts/disable-auto-update.sh` | CAF’ın kullanıcı zamanlayıcısını kapatır. Kişisel kurulumu korur. |

Zamanlayıcı ve beceri kurulu `~/.codex/caf/update.py` kopyasını kullanır. Bu dosya da kurulumun parçasıdır. Kaynak klasöründeki komutlar o klasörün sürümünü kullanır. Zamanlayıcıda etkinleştirme anındaki Python yorumlayıcısının tam yolu saklanır. Kalıcı bir Python 3.11+ kullanın. Yorumlayıcıyı kaldırmadan önce zamanlayıcıyı kapatın.

macOS kullanıcı oturumunda `~/Library/LaunchAgents/com.celebigil.caf.update.plist` yüklenir. Linux’ta standart `~/.config/systemd/user/` dizininde aynı adlı service ve timer kullanılır. Kullanıcı yöneticisinin başlamasından bir dakika sonra ve ardından altı saatte bir çalışır. Bilgisayar kapalıyken veya kullanıcı hizmeti çalışmazken kontrol yapılmaz. Yerel Windows zamanlayıcısı desteklenmez.

## Güven ve hata davranışı

Kaynak, GitHub’daki `celebigilfatih/celebigil-agent-framework` deposudur. İstemci HTTPS üzerinden herkese açık GitHub API’sini kullanır. Token saklamaz. Güven sınırı GitHub ve bu deponun yayın yetkilileridir. Bağımsız bir çevrimdışı yayın imzası aranmaz. Otomatik kurulumu açmak doğrulanan yayınların test ve kurulum koduna kullanıcı hesabınızla çalışma izni verir.

- GitHub’ın son kararlı yayını incelenir. Yalnızca daha yüksek ve aynı ana sürüm otomatik yüklenir. Yeni ana sürüme geçiş için açık karar ve elle kurulum gerekir. Taslak, ön sürüm veya basit bir main push işlemi otomatik yüklenmez.
- Hafif etiket, yayın notundaki tam commit, sabit depo kimliği, main push iş akışı ve dört test işi aynı sürümü doğrulamalıdır. Git geçici bir klasöre yalnız ilgili etiketi getirir. İndirilen commit ve VERSION kontrol edilir. Kullanıcının Git yapılandırması, çalışma dalı ve yerel düzenlemeleri kullanılmaz.
- Yerel testler, önizleme, kişisel dosya özetleri ve doğrulanmış yedek yazma işleminden önce denetlenir. Son dosya ve yedek kontrolü sırasında yakalanan hatalarda kurucu kendi yazdıklarını geri almaya çalışır. Eşzamanlı başka bir düzenlemeyi ezmez. Elektrik kesintisi veya yarıda öldürülen işlem için tam geri dönüş garantisi yoktur.
- Otomatik deneme sonuçları ve elle uygulamalar `~/.codex/caf/update.log` dosyasına yazılır. 64 KiB aşıldığında son 100 satır tutulur. Ağ hatasında sonraki kontrol beklenir. Çakışma ve doğrulama hatalarında masaüstü bildirimi denenir. Bildirimler oturum izinlerine ve Linux’ta notify-send bulunmasına bağlıdır.
- Geri almak için önce otomatik kontrolü kapatın. Kurulu sürüme ait kaynak klasöründe `./scripts/global.sh --restore --dry-run` ile planı inceleyin. Karar verdiğinizde `./scripts/global.sh --restore --apply` çalıştırın. Yedekler `~/.codex/caf-backups/` içinde kalır. Sonradan düzenlenen dosyalarda otomatik geri alma durur.

## Yeni kararlı sürüm yayımlama

1. VERSION, değişiklik notları, envanter ve testleri birlikte güncelleyin. Yeni dosyalar için eski sürümün `personal_payload` listesini ve yükseltme testini koruyun. `./scripts/validate.sh` çalıştırın.
2. Açık yayın izniyle main dalına gönderin. Aynı commit için `.github/workflows/validate.yml` içindeki Ubuntu ve macOS, Python 3.11 ve 3.14 işlerinin tamamının geçmesini bekleyin. Matris veya iş adı değişecekse eski güncelleyicilerin uyumunu önce sağlayın.
3. Bu commit’e işaret eden hafif `vX.Y.Z` etiketiyle kararlı GitHub Release yayımlayın. Yayın notlarına tek satırda `CAF-Commit: <40 karakterlik tam Git SHA>` ekleyin. Bu satırdaki iki noktadan sonra tek boşluk bırakın. Eski etiketi başka bir commit’e taşımayın.
4. Temiz kaynakta `./scripts/update.sh --verify-release` çalıştırın. Yeni sürüm sorunluysa daha yüksek bir düzeltme sürümü yayımlayın.
