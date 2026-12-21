# CAF 1.6.0 kurulumu ve otomatik güncelleme

Diğer bilgisayarda Codex’i normal kullanıcı hesabınızla açın ve aşağıdaki mesajı gönderin. Windows’ta WSL gerekmez. Zamanlayıcı istemiyorsanız 5. adımı çıkarın.

```text
Bu bilgisayardaki Codex hesabım için CAF 1.6.0’ı GitHub’dan kur
veya önceki kişisel kurulumu yükselt. İşlem yalnız bu hesabı kapsasın.

1. Windows’ta yerel PowerShell, Git for Windows, Python 3.11 veya
   üzeri ve %USERPROFILE%\.codex dizinini doğrula. WSL’ye geçme.
   Windows'ta aşağıdaki python komutu için gerekirse py -3 kullan.
   macOS ve Linux’ta uygun python3 sürümüyle ~/.codex dizinini kullan.
   Kalıcı bir Python yorumlayıcısı seç, sürümünü ve yolunu doğrula.
   Eksik sistem bileşenlerini veya özel CODEX_HOME ayarını bildir.
   Yönetici yetkisi, güvenlik ayarı değişikliği veya parola isteme.

2. Kısa bir yolda yeni bir klasöre aşağıdaki sürümü indir.
   git clone --branch v1.6.0 --single-branch --depth 1 https://github.com/celebigilfatih/celebigil-agent-framework.git caf-1.6.0
   Mevcut dosyaların üzerine yazma. Yeni kopyanın kökünde çalış.
   VERSION 1.6.0 olmalı. GitHub Release v1.6.0 içindeki CAF-Commit
   satırı, git rev-parse HEAD ve varsa verdiğim tam commit eşleşsin.

3. AGENTS.md, README.md, docs/Otomatik-Guncelleme.md ve betikleri
   incele. Şu komutları sırayla çalıştır. Her çıkış kodunu kontrol et.
   python -I -B -X utf8 scripts/update.py verify-release
   python -I -B -X utf8 scripts/caf.py validate
   python -I -B -X utf8 scripts/caf.py global --dry-run
   Kontroller başarısızsa veya yerel çakışma varsa kurulumu durdur.
   Hiçbir kontrolü atlama, özel bilgilerimi raporlama.

4. Önizleme yalnızca beklenen CAF dosyalarını gösteriyorsa yedekli
   kişisel kuruluma izin veriyorum. Değişiklik varsa uygula.
   python -I -B -X utf8 scripts/caf.py global --apply
   python -I -B -X utf8 scripts/caf.py global --dry-run
   İkinci kontrolde değişiklik kalmamalı. Kişisel talimatlarımı,
   config.toml, model, MCP ve izin ayarlarımı koru. Dokuz ajan, dokuz
   beceri, beş standart, üç şablon ve güncelleyiciyi doğrula.
   Windows’ta .codex/caf/caf_windows.py dosyasını da doğrula.
   Codex CLI varsa python -I -B -X utf8 tests/codex_smoke.py ile
   beceri keşfini kontrol et. Özel oturum içeriğini gösterme.

5. Windows Görev Zamanlayıcı, macOS launchd veya Linux systemd ile
   oturum açılışında ve altı saatte bir aynı ana sürümdeki kararlı
   CAF güncellemelerini uygulamaya izin veriyorum.
   python -I -B -X utf8 scripts/update.py enable
   python -I -B -X utf8 scripts/update.py status
   python -I -B -X utf8 scripts/update.py check
   Windows’ta yalnız kendi hesabıma ait Celebigil-CAF-Update görevini
   doğrula. Kullanıcı hizmeti engelliyse kurulumu koru, yönetici
   veya sistem hesabına geçmeden engeli belirt.

Sürümü, commit kimliğini, testleri, zamanlayıcı durumunu, yedek ve
kayıt konumunu, geri alma yöntemini Türkçe raporla. Proje kopyalarına
dokunma. Commit, push veya yayın yapma.
```
