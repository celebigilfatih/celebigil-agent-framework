# CAF 1.2.0 için yeni bilgisayar kurulumu

Diğer bilgisayarda Codex’i açın. Aşağıdaki mesajı gönderin. Belirli bir kopyayı kurmak için mesajın sonuna GitHub’daki tam commit kimliğini ekleyin.

```text
Bu bilgisayarda kullandığım Codex hesabına CAF 1.2.0’ı GitHub’dan
indirip kişisel kapsamda kur veya mevcut CAF 1.1.0 kurulumunu yükselt.
Depo https://github.com/celebigilfatih/celebigil-agent-framework.git

1. Önce işletim sistemini, Git’i, Codex’i ve Python 3.11+ erişimini
   kontrol et. Kurucu macOS veya Linux, POSIX kabuğu ve mevcut standart
   ~/.codex dizini gerektiriyor. Windows’ta yalnızca kullandığım Codex
   zaten WSL içinde çalışıyorsa o ortamı kullan. Desteklenmeyen bir
   ortamda hesap veya ayar değiştirmeden engeli bildir.

2. GitHub’dan boş, ayrı bir kaynak klasörüne git clone ile indir.
   Mevcut klasör veya yerel değişikliklerin üzerine yazma. Özel depo
   için yerel GitHub oturumunu kullan. Sohbette parola veya token isteme.
   Tam commit kimliği verdiysem o commit’i git switch --detach ile
   aç ve git rev-parse HEAD ile birebir doğrula. Aksi halde origin/main
   kullan. VERSION tam olarak 1.2.0 değilse kurulumu durdur.

3. AGENTS.md, README.md ve kurulum betiklerini incele. Depo kökünde
   sırayla şu komutları çalıştır. Bir kontrol başarısız olursa sonraki
   adıma geçmeden nedenini incele. Çakışan yerel dosyaları koru.

   ./scripts/validate.sh
   ./scripts/global.sh --dry-run

4. Kontroller geçerse ve önizleme yalnızca beklenen CAF dosyalarını
   gösteriyorsa kişisel kuruluma izin veriyorum. Değişiklik varsa
   kurucunun kendi yedekleme ve doğrulama mekanizmasını kullan.

   ./scripts/global.sh --apply
   ./scripts/global.sh --dry-run

   Son önizlemede değişiklik kalmadığını doğrula. Mevcut kişisel
   talimatların CAF dışındaki kısımlarını, config.toml dosyasını,
   model, izin ve MCP ayarlarını koru. Diğer projelere kurulum yapma.
   Eski bilgisayarın .codex dizinini veya kimlik bilgilerini kopyalama.

5. Kişisel kurulumda 6 ajan, $caf-init dahil 8 beceri, 5 standart ve
   3 şablonu doğrula. 7 proje profilini kaynak depoda bırak.
   Codex CLI varsa Python 3.11+ ile tests/codex_smoke.py çalıştır.
   Ayrıca CAF deposu dışında boş bir klasörde kişisel becerilerin
   keşfedildiğini kontrol et. Özel oturum içeriğini yazdırma.

6. Mümkünse geçici boş bir projede “$caf-init DemoProje için bir
   görev takip uygulamasının ilk sürümünü planla” isteğini dene.
   AGENTS.md, .caf/profile.md ve PLANS.md dosyalarını, tekrarında
   mükerrer içerik oluşmadığını ve uygulama kodu yazılmadığını kontrol et.

Sonuçları Türkçe bildir. Commit kimliğini, kurulan sürümü, kaynak ve
yedek konumlarını, geri alma yöntemini, geçen ve yapılamayan kontrolleri
ayrı yaz. Dosya kontrolleri ile gerçek model denemesini ayır.
Commit, push, dağıtım veya otomatik geri alma yapma.
```
