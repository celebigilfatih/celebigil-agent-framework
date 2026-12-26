# Celebigil Agent Framework

**CAF 1.7.0** projeler arasında ortak geliştirme kurallarını, Codex ajanlarını ve tekrar kullanılan iş akışlarını taşır. Her görevde hedefi, korunacak davranışı ve başarı ölçütünü yazmanız yeterli.

> $caf-ui-polish Medya kartlarındaki başlıkları hizala. PIDS bileşenlerini ve filtre davranışını koru. 375 ve 1440 piksel genişlikte uzun başlıklarla kontrol et.

Menüden bir CAF becerisi seçip görevi gönderdiğinizde ana ajan ilgili uzmanları çağırır. Bu örnekte `caf_design` ölçütleri belirler, `caf_frontend` düzenler ve `caf_qa` sonucu kontrol eder. Tek başına çalışmasını istiyorsanız “Alt ajan kullanma” yazın. [Görev dağılımı ve sınırlar](docs/CAF-Kullanim-Rehberi.md#uzman-ajanlarla-işi-paylaşmak)

Günlük kullanım için [etkileşimli HTML rehberini](docs/CAF-Kullanim-Rehberi.html) indirip tarayıcıda açın veya [Markdown sürümünü](docs/CAF-Kullanim-Rehberi.md) okuyun.

Yeni bilgisayarda [GitHub üzerinden kurulum mesajını](docs/GitHub-Kurulum-Promptu.md) Codex’e gönderin.

## Proje hafızası · CAF 1.7.0

[GitHub kurulum rehberi](docs/GitHub-Kurulum-Promptu.md) kişisel kurulumu açıklar. Otomatik güncelleme yalnızca kişisel CAF dosyalarını günceller. Mevcut projeler için hafıza komutunu ayrıca çalıştırın.

CDSK'daki proje başlangıç ve oturum devri düzeni, CAF'ın kanıt kurallarıyla birlikte çalışır. Önce proje ilkelerini ve kararları, sonra ortama göre güncel kayıtları ve son devri inceleyin. Geçmiş bir demo denemesi, başka ortamdaki bir veri aktarımının sonucunu göstermez.

Mevcut projeye yalnız hafıza eklemek için CAF kaynak dizininde Python 3.11 veya daha yeni bir sürüm kullanın. [Komutlar, kanıt biçimi ve geri dönüş](docs/Proje-Hafizasi.md)

```sh
python3.14 -I -B scripts/caf.py memory /proje/yolu --dry-run
python3.14 -I -B scripts/caf.py memory /proje/yolu --apply
# Güncel durumu ve devir notunu eldeki kanıtlarla doldurduktan sonra çalıştırın.
python3.14 -I -B scripts/caf.py memory /proje/yolu --check
```

## Bir görev ne zaman tamamlanır?

[Tamamlanma standardı](standards/testing.md) her görev sonunda tek bir durum bildirilmesini ister. Özellik geliştirmede kodun bitmesi ve derlemenin geçmesi tek başına yeterli değildir. Çalışan sistemde arayüz ile sunucu arasındaki akış, gerekiyorsa veritabanı kalıcılığı, uçtan uca kullanıcı yolculuğu, hata ve yetki reddi senaryoları ile regresyonlar sınanır.

| Durum | Ne anlama gelir? |
| --- | --- |
| `COMPLETED AND VERIFIED` | İstenen kapsam tamamlandı. Her kabul ölçütü ve zorunlu kontrol için başarılı test kanıtı var. |
| `IMPLEMENTED BUT UNVERIFIED` | Uygulama tamamlandı. Bilinen bir işlev hatası yok ancak gerekli kanıt eksik. |
| `PARTIALLY COMPLETED` | İşin bir bölümü teslim edildi. Kapsamda eksik var veya bir gereksinimin karşılanmadığı görüldü. |
| `BLOCKED` | Bir engel yüzünden hiçbir çıktı teslim edilemedi. |

[Görev şablonunda](templates/TASK.md) her ölçüt için test adımı, beklenen sonuç, gözlenen sonuç ve karar yer alır. Örneğin veritabanı kapalıysa kalıcılık doğrulanamaz. Yeni oturumda kayıt kayboluyorsa kalıcılık testi başarısızdır. Plan ve inceleme görevlerinde durum yalnızca istenen çıktıyı kapsar.

Gerekçe, gözlenen sonuçları açıklar. İstenen bir işlemin gerçekleştiğini söylemek için kanıt gerekir. Son satıra yalnızca durum adı yazılır. Örnek bir erişim engeli yanıtı aşağıdadır.

```text
Depoya okuma izni verilmediği için çalışma başlayamadı ve çıktı üretilemedi. Devam etmek için okuma erişimi gerekiyor.
BLOCKED
```

## Windows’ta başlangıç

Windows için WSL gerekmez. Normal kullanıcı hesabında Git for Windows ve kalıcı bir Python 3.11+ kurulumu kullanın. [Kurulum mesajı](docs/GitHub-Kurulum-Promptu.md) indirmeden zamanlayıcı kontrolüne kadar tüm adımları içerir.

Kararlı sürümün kaynak dizininde PowerShell ile önce `py -3 -I -B -X utf8 scripts/update.py verify-release` ve `py -3 -I -B -X utf8 scripts/caf.py validate` çalıştırın. Her adım başarılıysa ilerleyin.

```powershell
py -3 -I -B -X utf8 scripts/caf.py global --dry-run
py -3 -I -B -X utf8 scripts/caf.py global --apply
py -3 -I -B -X utf8 scripts/caf.py global --dry-run
py -3 -I -B -X utf8 scripts/update.py enable
py -3 -I -B -X utf8 scripts/update.py status
```

Son iki komut isteğe bağlı [Windows otomatik güncellemesini](docs/Otomatik-Guncelleme.md) etkinleştirir ve kontrol eder. Yalnızca bu hesaba ait `%USERPROFILE%\.codex` ve `%USERPROFILE%\.agents` dizinleri kullanılır. Proje kopyaları için `scripts/caf.py install` ve `scripts/caf.py sync` aynı parametreleri kabul eder.

## Kişisel CAF güncellemeleri

macOS ve Linux’ta [otomatik güncelleme](docs/Otomatik-Guncelleme.md) isteğe bağlıdır. Kişisel kurulumdan sonra `./scripts/enable-auto-update.sh` ile açın ve `./scripts/update-status.sh` ile doğrulayın. Kapatmak için `./scripts/disable-auto-update.sh` kullanın. Oturum başlangıcında ve altı saatte bir uygun kararlı sürüm denetlenir. Kaynak klasörünüz ve projelere kurulmuş kopyalar değişmez.

> $caf-update Kişisel CAF kurulumumu kontrol et. Aynı ana sürümde yeni kararlı yayın varsa doğrulayıp güncelle.

## Yeni projeyi başlatma

Kişisel CAF kuruluysa hedef klasörü Codex’te açın. İlk mesajınızda projeyi, kullanıcıyı ve ilk hedefi yazın.

> $caf-init Otobana, ikinci el araç arayanlar için bir ilan platformu. İlk sürümde alıcılar marka ve fiyatla filtreleme yapabilsin. Teknolojiye henüz karar vermedim.

Boş projede [`$caf-init`](.agents/skills/caf-init/SKILL.md) çalışma kurallarını `AGENTS.md`, alan bilgisini `.caf/profile.md`, mimari önerisini ve aşamaların kabul ölçütlerini `PLANS.md` içinde hazırlar. Uygulama koduna başlamaz. Yalnız öneri almak için “Dosya yazmadan önizle” ekleyin. İlk geliştirme için plandaki hedefi `$caf-feature` ile isteyebilirsiniz.

Mevcut projede etkin talimat dosyası ve varsa mevcut plan kullanılır. Kurucunun yönettiği profil ve CAF bloğu korunur. Projeye özgü bilgiler bloğun dışına yazılır. Aynı istek tekrarlandığında değişmeyen bölümler korunmalıdır.

Ekip için tam proje kurulumu yapacaksanız önce aşağıdaki `install.sh` adımını tamamlayın. Kişisel kurulumla başlatılan projede sonradan tam kuruluma geçerken kurucu mevcut yerel `.caf/profile.md` dosyasını korur ve çakışma bildirir.

## Bu klasörde başlama

Ajanlar [`.codex/agents/`](.codex/agents/) ve beceriler [`.agents/skills/`](.agents/skills/) altında doğrudan bulunur. Bu klasöre tekrar kurulum yapmayın. Kök [AGENTS.md](AGENTS.md) CAF'in bakımını, [kurulum şablonu](templates/AGENTS.md) hedef projenin çalışma kurallarını tanımlar.

Varsayılan proje ve kişisel talimatlarda dokuz ajanın görevleri ve tam adları bulunur. `$caf-feature` yazmadan da mimari inceleme için `caf_architect`, atanmış ortak kodu birleştirmek için `caf_engineering`, dağıtım ve geri dönüş incelemesi için `caf_devops` seçilir. Rol seçimi tek başına görev devri izni vermez. [Yönlendirme deneyleri](evals/README.md) iki kurulum kapsamını ayrı ayrı sınar.

Mevcut oturumda yeni tanımlar görünmüyorsa projeyi yeni bir Codex oturumunda açın. CLI'da `/skills` veya `$` ile becerileri inceleyin. Yerel yapılandırma ve güven ayrıntıları için [Codex uyumluluk notlarına](docs/codex.md) bakın.

macOS veya Linux üzerinde POSIX kabuğu ve Python 3.11+ yeterlidir. Üçüncü taraf Python paketi gerekmez. Gerekirse `CAF_PYTHON` ile yorumlayıcıyı seçin.

```sh
./scripts/validate.sh
```

## Kişisel Codex kurulumu · CAF-002

macOS veya Linux kullanıcı hesabındaki projelerde aynı dokuz ajanı ve dokuz beceriyi kullanmak için CAF kökünden çalıştırın. Kurucu standart `~/.codex` dizinini bekler. Önizleme dosya yazmaz.

```sh
./scripts/global.sh --dry-run
./scripts/global.sh --apply
./scripts/global.sh --dry-run
```

Son komut değişiklik kalmadığını bildirmelidir. Yeni bir Codex oturumunda `/skills` ile listeyi kontrol edin. Örneğin `$caf-release-review` ile mevcut sürümün kanıtlarını değerlendirebilirsiniz. Ajan ve beceri dosyaları kopyalanır. Elle yükseltme için doğrulanmış yeni sürümün kaynak klasöründe aynı komutları tekrarlayın.

| Konum | İçerik |
| --- | --- |
| `~/.codex/AGENTS.md` | Mevcut metne eklenen [kişisel CAF bölümü](templates/GLOBAL.md). Dolu `AGENTS.override.md` varsa bölüm oraya eklenir. |
| `~/.codex/agents/` | Altı `caf_*` ajanı |
| `~/.agents/skills/` | Dokuz `caf-*` becerisi |
| `~/.codex/caf/` | Güncelleyici, standartlar, şablonlar ve kurulumun SHA-256 özetlerini içeren manifest |
| `~/.codex/caf-backups/` | İşlem öncesi mevcut dosyalar, etkin talimatlar ve varsa `config.toml` kopyası |

- Kişisel kurulum model, düşünme düzeyi, güven, MCP veya izin ayarlarını değiştirmez. Ajanlar oturumun model seçimini devralır. GPT-6.3 Astra seçiliyse her ajana ayrı model yazmanız gerekmez.
- Global kurulumla aynı becerileri her projeye tekrar kurmanız gerekmez. Projeye özgü yönergeleri proje kökündeki `AGENTS.md` içinde tutun. Gerekirse ilgili profili `.caf/profile.md` yoluna ekleyin. Tam proje kurulumu ekip paylaşımı içindir. İki katmanda aynı adlı beceriler seçicide iki kez görünebilir.
- Her yazma işleminden önce sadece ilgili dosyalar kullanıcıya özel bir yedek dizinine alınır ve okunarak doğrulanır. Yedekler hassas ayarlar içerebilir. Depoya eklemeyin. Oturum geçmişi ve kimlik doğrulama dosyaları kapsam dışındadır.
- Geri almadan önce etkin zamanlayıcıyı kapatın. Son kurulumu geri almak için `./scripts/global.sh --restore --dry-run` ile listeyi inceleyin. Geri alma kararı verdiğinizde `./scripts/global.sh --restore --apply` çalıştırın. Yalnızca CAF dosyaları ve etkin talimat dosyası önceki haline döner. Sonradan değişmiş talimatlar veya yönetilen dosyalar varsa otomatik geri alma durur. Yedekler saklanır. Kurucu ve geri alma aracı `config.toml` dosyasına yazmaz.

## Başka bir projeye kurulum

Komutları CAF kökünden çalıştırın. Hedef, mevcut bir proje dizini olmalıdır. Örnekteki yolu kendi proje kökünüzle değiştirin.

```sh
hedef="/tam/yol/pozitif-os"
./scripts/install.sh "$hedef" --profile pozitif-os --dry-run
```

Önizlemede `+` yeni dosyayı, `~` güncellemeyi gösterir. Hedefi ve önerilen dosyaları kontrol ettikten sonra aynı komutu `--apply` ile çalıştırın.

```sh
./scripts/install.sh "$hedef" --profile pozitif-os --apply
./scripts/sync.sh "$hedef" --dry-run
```

İkinci komuttan beklenen sonuç **Değişiklik yok.** Hedefte yeni bir Codex oturumu açarak profilin ve becerilerin görüldüğünü kontrol edin. Bu iki proje komutu yalnızca hedef dizini günceller. Her proje kendi kopyasını kullanır.

## Güncelleme ve geri dönüş

Yeni CAF sürümünü aldıktan sonra `./scripts/sync.sh "$hedef"` ile planı inceleyin. `./scripts/sync.sh "$hedef" --apply` ile uygulayın. Profil belirtilmezse kurulu profil korunur. Profil değiştirmek için iki aşamada da `--profile` ekleyin.

- Kurulum etkin kök talimat dosyasına `<!-- CAF:BEGIN -->` ve `<!-- CAF:END -->` arasında bir bölüm ekler. Proje kurallarınızı bu bölümün dışında tutun. Mevcut dosyanın önceki içeriği ve sonradan eklediğiniz dış metin korunur.
- Dağıtım dokuz ajanı, dokuz beceriyi, seçilen `.caf/profile.md` dosyasını, standartları ve üç şablonu içerir. `.caf/manifest.json` sürümü, profili, dosya özetlerini ve talimat bölümünün özetini saklar. Ekip içinde eşitlemek için manifesti de dağıtımla birlikte sürüm kontrolünde tutun.
- Kurucu mevcut `.codex/config.toml` dosyasını değiştirmez. Kapalı ajanlar, bilinen ad çakışmaları, değişmiş yönetilen dosyalar ve hedef yollardaki sembolik bağlantılar yazmayı durdurur. Denetim proje köküyle sınırlıdır. Bağlı üçüncü taraf becerileri, farklı YAML biçimleri veya üst dizin ayarları ayrıca incelenmelidir.
- Yerel değişiklikte otomatik üzerine yazma yoktur. Çakışan dosyayı kurulu sürümle karşılaştırın. Projeye özgü kuralları CAF bölümü dışına, özel becerileri farklı isimli bir klasöre alın. Eski yönetilen içeriği geri yükledikten sonra önizlemeyi yineleyin.
- Üzerine yazılacak dosyalar önce `.caf/backups/caf-…/` altında göreli yollarıyla yedeklenir. Yedekleri paylaşmayın. Yakalanan yazma hatasında araç yaptığı dosya değişikliklerini geri almaya çalışır. Güç kaybına karşı proje yedeğinizi ayrıca koruyun.
- Elle geri dönüşte işlem çıktısındaki yedek dizinini ve önizleme listesini kullanın. Sonradan yapılan düzenlemeleri koruyarak değişmiş dosyaları ve varsa eski manifesti aynı göreli yollara geri alın. İlk kurulumda yedeği olmayan yeni dosyaları yalnızca içeriklerini doğruladıktan sonra kaldırın. Önceden var olan klasörleri topluca silmeyin.

## Hangi beceriyi kullanmalı?

| Beceri | Örnek görev |
| --- | --- |
| `$caf-update` | Kişisel kurulumu ve otomatik kontrolün durumunu bildir. |
| `$caf-init` | Yeni proje için kuralları, profili ve ilk sürüm planını hazırla. |
| `$caf-ui-audit` | Medya ekranındaki klavye akışını incele. Dosyaları değiştirmeden sorunları önceliklendir. |
| `$caf-ui-redesign` | Filtreleri masaüstünde sol panele, mobilde açılır panele taşı. Seçimi koru. |
| `$caf-ui-polish` | Kart boşluklarını tasarım sistemine uyarla. Sayfa düzenini koru. |
| `$caf-feature` | Alarm listesine zaman sıralaması ekle. Tarihsiz kayıtlar iki yönde de sonda kalsın. |
| `$caf-debug` | Bağlantı geri geldiğinde oluşan çift kaydı yeniden üret ve regresyon testiyle düzelt. |
| `$caf-security` | Rol değişikliğini yetki matrisi ve kayıt mahremiyetine göre salt okunur incele. |
| `$caf-release-review` | Aday sürümün test ve geri dönüş kanıtlarını değerlendir. Yayın yapma. |

## Uzman ajanlar

CAF 1.7.0 dokuz ajan içerir. Yeni roller için güncel kaynakla kurulan güvenilir bir projede yeni Codex oturumu açın.

| Ajan | Sorumluluk |
| --- | --- |
| `caf_architect` | Mimari seçenekler ve uyumluluk |
| `caf_design` | Kullanıcı akışları ve görsel tutarlılık |
| `caf_backend` | API sözleşmesini, iş kurallarını ve sunucudaki yetki kontrollerini uygula. Geçersiz ve yetkisiz istekleri sına. |
| `caf_frontend` | Bileşenleri, istemci durumunu ve API bağlantısını uygula. Klavye kullanımını, hata ve yeniden deneme akışını sına. |
| `caf_database` | Şemayı, kısıtları, indeksleri ve geçiş dosyalarını hazırla. İzinli geçici veritabanında kalıcılığı ve geri dönüşü sına. |
| `caf_engineering` | Küçük bir özelliği uçtan uca uygula veya uzmanların çalışmalarını sana ayrılmış dosyalarda birleştir. |
| `caf_security` | Yetki ve veri koruma incelemesi |
| `caf_qa` | Kabul ölçütlerinin bağımsız doğrulanması |
| `caf_devops` | Dağıtım ve geri dönüş koşulları |

İş paylaşımı için [mühendislik standardını](standards/engineering.md) izleyin. Uzmanları açıkça seçebilirsiniz.

> Dil tercihini katmanlara böl. caf_frontend seçim ve hata ekranını, caf_backend PUT /language isteğini ve yetki denetimini, caf_database kullanıcı ve kurum bazında tekillik kısıtını üstlensin. Önce sözleşmeyi netleştir. Her dosyaya tek sorumlu ata. caf_qa yeni oturumu, hatalı isteği ve yetkisiz erişimi bağımsız sınasın. Canlı veriye dokunma.

> Medya ekranındaki değişikliği incele. caf_design görsel tutarlılığı, caf_qa filtreleme ve seçim akışını bağımsız kontrol etsin. Dosya değiştirmeden bulguları kanıtlarıyla birleştir.

Her görev için bütün ajanları çalıştırmak gerekmez. Ajan sayısını üçle sınırlamak isteyen projeler [örnek ayarı](templates/config.example.toml) mevcut `[agents]` tablosuyla birleştirebilir. Örnek otomatik kurulmaz.

## Profiller ve kalite kontrolü

İlk kurulumda profil belirtilmezse [generic](profiles/generic.md) seçilir. Diğer seçenekler [pozitif-os](profiles/pozitif-os.md), [pozitifikir-web](profiles/pozitifikir-web.md), [mecra](profiles/mecra.md), [infrascope](profiles/infrascope.md), [threatscope](profiles/threatscope.md) ve [pozitif-intelligence](profiles/pozitif-intelligence.md). Profiller başlangıç şablonlarıdır. Teknoloji ve iş kurallarını ilgili depoda doğrulayın.

[Standartlar](standards/) mühendislik, tasarım, güvenlik, test ve yayını kapsar. [TASK](templates/TASK.md), [PLANS](templates/PLANS.md) ve [ADR](templates/ADR.md) şablonlarını görevin kapsamına göre kullanın.

- `./scripts/validate.sh` kaynakları ve geçici projelerde dağıtım davranışını sınar. [CI](.github/workflows/validate.yml) macOS, Linux ve Windows üzerinde Python 3.11 ve 3.14 ile sınar.
- `python3 tests/codex_smoke.py` yerel Git ve Codex CLI ile isteğe bağlı yükleme kontrolü yapar. Geçici bir Codex ana dizini ve test projesi kullanır.
- [Değerlendirme yöntemi](evals/README.md) dokuz örnek görevle çıktı kalitesini ölçmek içindir.
- [Doğrulama raporu](docs/validation.md) ve [sürüm geçmişi](CHANGELOG.md) doğrulama kapsamını açıklar.
