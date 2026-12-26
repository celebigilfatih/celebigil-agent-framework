# CAF 1.7 · Proje hafızası

Yeni oturumda ilk soru, hangi işin hangi ortamda hangi tarihte doğrulandığıdır. CDSK'nın başlangıç belgesi ve oturum devri yaklaşımı CAF'ın kabul ölçütleriyle birlikte kullanılır.

## Mevcut projeye ekleme

CAF kaynak dizininde [önizleme ve uygulama komutlarını](../README.md#proje-hafızası--caf-170) çalıştırın. Windows'ta yorumlayıcı olarak `py -3` kullanılabilir. Python 3.11 ve üzeri gerekir. Tam proje kurulumu gerekmez. Kişisel kurulum ve başka projeler değişmez. Yeni projede 1.7 sürümünün `caf-init` becerisi aynı düzeni rehber olarak kullanır.

1. `memory HEDEF --dry-run` yazılacak dosyaları listeler. Bayraksız komut da önizlemedir. Eşdeğer belgeleri önceden kontrol edin.
2. `--apply` eksik belgeleri oluşturur. Etkin AGENTS dosyasına gerekirse kurucu bloğu dışında talimat ekler. Mevcut talimatın yedeği hedefin `.caf/backups/` dizinindedir. Önceden var olan durum, devir, karar ve profil dosyalarını değiştirmez. Korunan özel bir başlangıç belgesine yeni bağlantıları proje sahibiyle aynı dilde ekleyin.
3. Yeni iskeletin kontrolden geçmesi beklenmez. Gerçek gözlemleri girin. Tarihsel raporları önceki sürüme bağlayın. Bekleyen kanıtın neden eksik olduğunu yazın.
4. `--check` dosya düzenini, revizyonu ve durum tablosunu salt okunur denetler. Yeni bir oturumda son kayıtları ve çalışma ağacını ayrıca inceleyin. Çıkış kodu 0 biçim ve sürüm kontrolünün geçtiğini gösterir. Canlı ortama bağlanmaz, kullanıcı beyanını doğrulamaz.

## Öncelik ve kaynaklar

| Soru | Önce incelenecek kaynak |
| --- | --- |
| Ne yapmaya yetkiliyiz? | Etkin talimatlar, kullanıcı kapsamı ve proje ilkeleri |
| Hangi karar kabul edildi? | Anayasa, kabul edilmiş kararlar, ürün kapsamı ve onaylı yol haritası |
| Ne oldu? | Aynı ortamdaki tarihli gözlem, doğrulanan kayıt veya ilgili test |
| Kullanıcı hangi bilgiyi düzeltti? | Tarihli kullanıcı beyanı, ilgili ortam ve önceki gözlemin sınırı |
| Nereden devam edeceğiz? | Başlangıç sayfası, durum, devir, açık konular, Git farkı ve ilgili kod |

`PROJECT_BOOT.md` giriş noktasıdır. `.caf/decisions.md` kabul edilen kararları veya mevcut ADR bağlantılarını taşır. `.caf/known-issues.md` çelişen kaynakları, etkisini ve güvenli kontrolü saklar. İnceleme ve önizlemede kayıt yazılmaz. Durumu değiştiren işlerde devri, ilgili kararları, yol haritasını ve değişiklik günlüğünü birlikte güncelleyin.

Anayasa ve yol haritası için `docs/`, proje kökü ve `docs/00-product/` taranır. Değişiklik günlüğü için kök ve `docs/` kullanılır. Bir belge birden fazla konumdaysa komut yazmadan durur. Diğer adlarda tutulan eşdeğer belgeler için önizlemeyi inceleyip mevcut belgelere bağlantı verin. Kurulumun yönettiği profil ve şablonlar proje hafızasının parçası olarak değiştirilmez.

## Durum ve devir

`.caf/current-state.md` ve `.caf/session-handoff.md` başına aynı `<!-- CAF:revision FULL_SHA -->` satırını ekleyin. FULL_SHA yerine gözden geçirilen Git sürümünün tam kimliğini yazın. Henüz commit olmayan veya Git kullanmayan projede `unversioned` kullanın. Devirde amaç, değişen dosyalar, çalışma ağacı, beklenen ve gözlenen sonuçlar, atlanan testler, onaylar, geri dönüş ve ilk güvenli adım bulunur.

| Konu | Ortam | Durum | Tarih | Kaynak | Bulgular |
| --- | --- | --- | --- | --- | --- |
| Aktarım | Demo | verified | 2026-12-24 | Yerel kontrol | Deneme önizlemede durdu. |
| Aktarım | Gerçek sağlayıcı | reported | 2026-12-26 | Proje sahibi | Veri daha önce çekildi. |
| Mutabakat | Gerçek sağlayıcı | pending | 2026-12-26 | İnceleme | Mevcut aktarım geçmişi incelenmedi. |

Her konu ve ortam için tek satır yazın. Durumlar `reported` beyan, `verified` gözlem, `pending` eksik kanıt, `failed` gözlenen hata, `conflict` çelişki anlamına gelir. Tablo hücrelerinde dikey çizgi kullanmayın. Özel veri, parola, oturum dökümü veya ham kayıt kopyalamayın. Kaynaklar uyuşmazsa planı otomatik değiştirmeyin. Önce tarih, ortam ve kapsamı karşılaştırın. Durum sorgusu, bir işlemi yineleme izni vermez.

## Sınırlar ve geri dönüş

Revizyon kontrolü kayıt sürümünün HEAD geçmişinde olduğunu ve iki sürüm arasında hafıza belgeleri, etkin talimatlar ile PLANS.md dışındaki dosyaların değişmediğini denetler. Sığ geçmişte eski sürüm bulunamazsa doğrulama durur. Kaydedilmemiş değişiklikleri `git status --short --branch` ile ayrıca inceleyin. Komut belgelerin anlamını, geçmişteki bir gözlemin güncelliğini veya bir ajanın her talimata uyduğunu garanti etmez.

Yazma hatasında kurucu yalnızca kendi yazdığı ve o sırada değişmemiş dosyaları geri alır. Elle geri dönüş için önizleme listesini ve talimat yedeğini karşılaştırın. Sonradan eklenmiş kayıtları saklayın. Yalnız onaylanan değişiklikleri geri alın. Kişisel CAF geri alma komutu proje belgelerini yönetmez.
