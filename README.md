# Celebigil Agent Framework

**CAF 1.0.0** projeler arasında ortak geliştirme kurallarını, Codex ajanlarını ve tekrar kullanılan iş akışlarını taşır. Her görevde hedefi, korunacak davranışı ve başarı ölçütünü yazmanız yeterli.

> $caf-ui-polish Medya kartlarındaki başlıkları hizala. PIDS bileşenlerini ve filtre davranışını koru. 375 ve 1440 piksel genişlikte uzun başlıklarla kontrol et.

## Bu klasörde başlama

Ajanlar [`.codex/agents/`](.codex/agents/) ve beceriler [`.agents/skills/`](.agents/skills/) altında doğrudan bulunur. Bu klasöre tekrar kurulum yapmayın. Kök [AGENTS.md](AGENTS.md) CAF'in bakımını, [kurulum şablonu](templates/AGENTS.md) hedef projenin çalışma kurallarını tanımlar.

Mevcut oturumda yeni tanımlar görünmüyorsa projeyi yeni bir Codex oturumunda açın. CLI'da `/skills` veya `$` ile becerileri inceleyin. Yerel yapılandırma ve güven ayrıntıları için [Codex uyumluluk notlarına](docs/codex.md) bakın.

macOS veya Linux üzerinde POSIX kabuğu ve Python 3.11+ yeterlidir. Üçüncü taraf Python paketi gerekmez. Gerekirse `CAF_PYTHON` ile yorumlayıcıyı seçin.

```sh
./scripts/validate.sh
```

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

İkinci komuttan beklenen sonuç **Değişiklik yok.** Hedefte yeni bir Codex oturumu açarak profilin ve becerilerin görüldüğünü kontrol edin. CAF sistem genelinde kurulum yapmaz. Her proje kendi kopyasını kullanır.

## Güncelleme ve geri dönüş

Yeni CAF sürümünü aldıktan sonra `./scripts/sync.sh "$hedef"` ile planı inceleyin. `./scripts/sync.sh "$hedef" --apply` ile uygulayın. Profil belirtilmezse kurulu profil korunur. Profil değiştirmek için iki aşamada da `--profile` ekleyin.

- Kurulum etkin kök talimat dosyasına `<!-- CAF:BEGIN -->` ve `<!-- CAF:END -->` arasında bir bölüm ekler. Proje kurallarınızı bu bölümün dışında tutun. Mevcut dosyanın önceki içeriği ve sonradan eklediğiniz dış metin korunur.
- Dağıtım altı ajanı, yedi beceriyi, seçilen `.caf/profile.md` dosyasını, standartları ve üç şablonu içerir. `.caf/manifest.json` sürümü, profili, dosya özetlerini ve talimat bölümünün özetini saklar. Ekip içinde eşitlemek için manifesti de dağıtımla birlikte sürüm kontrolünde tutun.
- Kurucu mevcut `.codex/config.toml` dosyasını değiştirmez. Kapalı ajanlar, bilinen ad çakışmaları, değişmiş yönetilen dosyalar ve hedef yollardaki sembolik bağlantılar yazmayı durdurur. Denetim proje köküyle sınırlıdır. Bağlı üçüncü taraf becerileri, farklı YAML biçimleri veya üst dizin ayarları ayrıca incelenmelidir.
- Yerel değişiklikte otomatik üzerine yazma yoktur. Çakışan dosyayı kurulu sürümle karşılaştırın. Projeye özgü kuralları CAF bölümü dışına, özel becerileri farklı isimli bir klasöre alın. Eski yönetilen içeriği geri yükledikten sonra önizlemeyi yineleyin.
- Üzerine yazılacak dosyalar önce `.caf/backups/caf-…/` altında göreli yollarıyla yedeklenir. Yedekleri paylaşmayın. Yakalanan yazma hatasında araç yaptığı dosya değişikliklerini geri almaya çalışır. Güç kaybına karşı proje yedeğinizi ayrıca koruyun.
- Elle geri dönüşte işlem çıktısındaki yedek dizinini ve önizleme listesini kullanın. Sonradan yapılan düzenlemeleri koruyarak değişmiş dosyaları ve varsa eski manifesti aynı göreli yollara geri alın. İlk kurulumda yedeği olmayan yeni dosyaları yalnızca içeriklerini doğruladıktan sonra kaldırın. Önceden var olan klasörleri topluca silmeyin.

## Hangi beceriyi kullanmalı?

| Beceri | Örnek görev |
| --- | --- |
| `$caf-ui-audit` | Medya ekranındaki klavye akışını incele. Dosyaları değiştirmeden sorunları önceliklendir. |
| `$caf-ui-redesign` | Filtreleri masaüstünde sol panele, mobilde açılır panele taşı. Seçimi koru. |
| `$caf-ui-polish` | Kart boşluklarını tasarım sistemine uyarla. Sayfa düzenini koru. |
| `$caf-feature` | Alarm listesine zaman sıralaması ekle. Tarihsiz kayıtlar iki yönde de sonda kalsın. |
| `$caf-debug` | Bağlantı geri geldiğinde oluşan çift kaydı yeniden üret ve regresyon testiyle düzelt. |
| `$caf-security` | Rol değişikliğini yetki matrisi ve kayıt mahremiyetine göre salt okunur incele. |
| `$caf-release-review` | Aday sürümün test ve geri dönüş kanıtlarını değerlendir. Yayın yapma. |

## Uzman ajanlar

| Ajan | Sorumluluk |
| --- | --- |
| `caf_architect` | Mimari seçenekler ve uyumluluk |
| `caf_design` | Kullanıcı akışları ve görsel tutarlılık |
| `caf_engineering` | Atanan dosyalarda uygulama ve regresyon testleri |
| `caf_security` | Yetki ve veri koruma incelemesi |
| `caf_qa` | Kabul ölçütlerinin bağımsız doğrulanması |
| `caf_devops` | Dağıtım ve geri dönüş koşulları |

Örnek görevde uzmanları açıkça seçebilirsiniz.

> Medya ekranındaki değişikliği incele. caf_design görsel tutarlılığı, caf_qa filtreleme ve seçim akışını bağımsız kontrol etsin. Dosya değiştirmeden bulguları kanıtlarıyla birleştir.

Her görev için bütün ajanları çalıştırmak gerekmez. Ajan sayısını üçle sınırlamak isteyen projeler [örnek ayarı](templates/config.example.toml) mevcut `[agents]` tablosuyla birleştirebilir. Örnek otomatik kurulmaz.

## Profiller ve kalite kontrolü

İlk kurulumda profil belirtilmezse [generic](profiles/generic.md) seçilir. Diğer seçenekler [pozitif-os](profiles/pozitif-os.md), [pozitifikir-web](profiles/pozitifikir-web.md), [mecra](profiles/mecra.md), [infrascope](profiles/infrascope.md), [threatscope](profiles/threatscope.md) ve [pozitif-intelligence](profiles/pozitif-intelligence.md). Profiller başlangıç şablonlarıdır. Teknoloji ve iş kurallarını ilgili depoda doğrulayın.

[Standartlar](standards/) mühendislik, tasarım, güvenlik, test ve yayını kapsar. [TASK](templates/TASK.md), [PLANS](templates/PLANS.md) ve [ADR](templates/ADR.md) şablonlarını görevin kapsamına göre kullanın.

- `./scripts/validate.sh` kaynakları ve geçici projelerde dağıtım davranışını sınar. [CI](.github/workflows/validate.yml) aynı komutu macOS ve Linux için tanımlar.
- `python3 tests/codex_smoke.py` yerel Git ve Codex CLI ile isteğe bağlı yükleme kontrolü yapar. Geçici bir Codex ana dizini ve test projesi kullanır.
- [Değerlendirme yöntemi](evals/README.md) yedi örnek görevle çıktı kalitesini ölçmek içindir.
- [Doğrulama raporu](docs/validation.md) ve [sürüm geçmişi](CHANGELOG.md) ilk sürümün sınırlarını açıklar.
# celebigil-agent-framework
