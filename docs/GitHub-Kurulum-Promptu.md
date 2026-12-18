# CAF 1.3.0 kurulumu ve otomatik güncelleme

Yeni bilgisayarda Codex’i kendi hesabınızla açın. Aşağıdaki mesajı gönderin. Zamanlayıcıyı istemiyorsanız 5. adımı çıkarın. Kurulum ve zamanlayıcı her kullanıcı hesabı için ayrıdır.

```text
Kullandığım Codex hesabına CAF 1.3.0'ı kur veya mevcut CAF 1.1.0 ya da
1.2.0 kurulumunu yükselt. Kişisel dosyalarımı, mevcut projelerimi,
config.toml, model, MCP, izin ve güven ayarlarımı koru.

1. macOS veya Linux, POSIX kabuğu, Git, Python 3.11+, standart
   ~/.codex dizini ve GitHub HTTPS erişimini kontrol et. Windows'ta
   yalnızca bu Codex hesabı WSL içinde çalışıyorsa o ortamı kullan.
   Başka bir hesabı, root'u veya farklı bir Codex dizinini hedefleme.

2. Boş ve ayrı bir kaynak dizinine şu sürümü indir.
   git clone --branch v1.3.0 --single-branch --depth 1 https://github.com/celebigilfatih/celebigil-agent-framework.git caf-1.3.0
   Mevcut klasörlerin üzerine yazma. Yeni kopyanın kökünde VERSION
   1.3.0 olmalı. GitHub Releases sayfasında v1.3.0 kararlı yayınının
   CAF-Commit satırını git rev-parse HEAD ile karşılaştır. Mesajda
   tam commit kimliği verdiysem onu da doğrula. Eşleşmezse dur.

3. AGENTS.md, README.md, docs/Otomatik-Guncelleme.md ve kurulum
   betiklerini incele. Aşağıdaki kontrolleri sırayla çalıştır.
   ./scripts/update.sh --verify-release
   ./scripts/validate.sh
   ./scripts/global.sh --dry-run
   Bir kontrol başarısızsa veya yerel çakışma varsa kurulum yapma.
   Sorunu teşhis et ve mevcut içeriği koru.

4. Önizleme yalnız beklenen CAF yollarını gösteriyorsa yedekli
   kişisel kurulum için izin veriyorum. Değişiklik varsa uygula.
   ./scripts/global.sh --apply
   ./scripts/global.sh --dry-run
   Son önizlemede değişiklik kalmadığını doğrula. Altı ajan, dokuz
   beceri ($caf-init ve $caf-update dahil), beş standart, üç şablon
   ve ~/.codex/caf/update.py dosyasını kontrol et. Yedi proje profili
   kaynakta kalsın. CLI varsa Python 3.11+ ile tests/codex_smoke.py
   çalıştır. Kaynak dışında kişisel becerilerin keşfini ayrıca sınayıp
   özel oturum metnini ve kimlik bilgilerini rapordan çıkar.

5. Bu hesapta macOS launchd veya Linux systemd kullanıcı zamanlayıcısı
   ile oturum açılışında ve altı saatte bir aynı ana sürümdeki kararlı
   CAF güncellemelerinin otomatik uygulanmasına izin veriyorum.
   ./scripts/enable-auto-update.sh
   ./scripts/update-status.sh
   ./scripts/update.sh --dry-run
   Kullanıcı hizmeti yoksa kişisel kurulumu koru ve otomatik kontrolün
   etkinleşmediğini bildir. Yönetici veya sistem hizmetine geçme.

Sürümü, commit kimliğini, testleri, yedek ve kayıt konumunu, zamanlayıcı
durumunu ve geri alma yöntemini Türkçe bildir. Uygulama projelerine
dokunma. Commit, push veya yayın yapma.
```
