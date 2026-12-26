# Sürüm geçmişi

## 1.7.0 · 26 Aralık 2026

- [Proje hafızası](docs/Proje-Hafizasi.md) başlangıç sırasını, kararları, ortam bazında gözlemleri ve oturum devrini birleştirir. Kullanıcı düzeltmeleri kaynağıyla korunur.
- `memory` komutu kurulumdan bağımsız önizleme, eksikleri ekleme ve kayıt kontrolü sağlar. Mevcut profil ve kurucu manifesti değişmez.
- Dokuz beceride açık çağrı için görev paylaşımı ve Türkçe menü başlıkları tanımlandı. Örtük eşleşmede veya kullanıcı istemediğinde görev paylaşımı yapılmaz.
- Git geçmişini sınayan test kendi geçici kayıtlarını oluşturur. Güncelleyicinin yalnız HTTPS kuralı korunur.
- 1.6.1 yönlendirme kayıtları özgün girdileriyle denetlenir. Yeni model performansı için ayrı ölçüm gerekir.

## 1.6.1 · 21 Aralık 2026

- Kişisel ve proje talimatları, `$caf-feature` yazılmadığında da dokuz ajanın tam adını ve sorumluluğunu verir. Mimari inceleme, ortak kod entegrasyonu ve dağıtım incelemesi için yanlış ad türetilmesi düzeltildi.
- Doğrulama eksik veya uydurma ajan adlarını reddeder. [Yönlendirme deneylerinde](docs/validation.md) iki kapsamda toplam 12 model oturumu, 12 tam ajan listesi ve 108 doğru görev eşleşmesi kaydedildi.

## 1.6.0 · 21 Aralık 2026

- `caf_frontend`, `caf_backend` ve `caf_database` ile ajan sayısı dokuza çıktı. Proje ve kişisel kurulum, eşitleme, eski yedeklerin geri yüklenmesi ve ad çakışmaları bu roller için sınandı.
- Uygulama dosyalarının sahipliği, sözleşme değişiklikleri, uzmanlar arası devir ve bağımsız doğrulama kuralları eklendi. [Dil tercihi deneyi](docs/validation.md) üç gerçek model çıktısını birlikte çalıştırıyor.

## 1.5.1 · 19 Aralık 2026

- Teslim gerekçesi gözlenen sonuçlara dayanır. Erişim engeli nedeniyle çalışma başlayamadığında yapılmamış işlemler başarı olarak bildirilemez. Kalıcılık hatalarında beklenen değer, yeni oturumdaki değer ve veritabanı sonucu birlikte açıklanır.
- Son satırda tek bir düz metin durum adı bulunur. Değerlendirme aracı gerekçe, karar ve biçimi ayrı ayrı denetler.
- [Model değerlendirmesinin](docs/validation.md) son serisinde 18 proje ve 12 kişisel yanıt üç denetimi de geçti. İlk puanlar ve yeniden puanlama sonuçları saklandı.

## 1.5.0 · 19 Aralık 2026

- Proje ve kişisel kurulumlara sekiz maddelik tamamlanma standardı, kabul ölçütü başına test kanıtı ve dört görev durumu eklendi. `caf-feature` değerlendirmesi eksik kanıt ile başarısız testi ayrı ele alıyor.
- Mühendislik ve kalite kontrol ajanları ile görev ve plan şablonları güncellendi. Kurucu eksik durum adlarını ve atlanan standart maddelerini denetler.
- [Model değerlendirmesi](docs/validation.md) altı senaryonun üçer tekrarını kapsar. Son seride 18 kararın tamamı doğru çıktı. Kayıtlar çevrimdışı yeniden puanlanabilir.

## 1.4.0 · 18 Aralık 2026

- Yerel Windows kurulumu, güncelleme, geri alma ve kullanıcıya özel Görev Zamanlayıcı desteği eklendi. WSL gerekli değildir.
- Windows’ta yedek izinleri, işlem kilitleri, bağlantı denetimleri ve kişisel dizin ayrımı eklendi.
- Yayın doğrulaması artık macOS, Linux ve Windows’ta altı test işini denetler. 1.3.0 istemcileri mevcut dört işin adları korunarak desteklenir.

## 1.3.0 · 18 Aralık 2026

- `$caf-update` ve kullanıcı zamanlayıcıları eklendi. Kararlı GitHub yayınları oturum başlangıcında ve altı saatte bir kontrol edilebilir.
- Etiket, commit, dört GitHub Actions işi, sürüm ve yerel testler denetlenir. Eski kişisel kurulumlar ve yedek kapsamları korunur. Kurucu son doğrulamayı geri alma kapsamına aldı.
- Kişisel güncelleyici de yönetilen dosyalara dahil edildi. Yeni bilgisayar kurulum mesajı ve dokuzuncu değerlendirme senaryosu güncellendi.

## 1.2.0 · 18 Aralık 2026

- `$caf-init` yeni veya mevcut projelerde kuralları, profili, mimari önerisini ve ilk sürüm planını hazırlar. Sekizinci beceriye bir değerlendirme senaryosu eklendi.
- Kişisel kurucu 1.1.0 dosya listesini tanır. Yeni beceriyi eklemeden önce eski yedeği ve yerel çakışmaları denetler. Geri alma önceki kurulumun dosya listesini korur.

## 1.1.0 · 14 Aralık 2026

- CAF-002 ile kişisel kurulum, güncelleme, önizleme ve son kurulumdan geri dönüş eklendi.
- Mevcut yapılandırma değiştirilmeden yedeklenir. Dosyalar yazılmadan önce kopyalar doğrulanır.
- Global kurulum için beş test ve proje dışı Codex CLI yükleme kontrolü eklendi.

## 1.0.0 · 14 Aralık 2026

- Altı uzman ajan ve yedi beceri proje düzeyinde kullanıma hazırlandı.
- Genel profil ve altı proje profili, beş geliştirme standardı ve görev şablonları eklendi.
- Kurulum ve sürüm eşitleme için önizleme, çakışma kontrolü, yedekleme ve dosya doğrulaması eklendi.
- Yerel dağıtım testleri, isteğe bağlı Codex CLI kontrolü, CI iş akışı ve yedi değerlendirme senaryosu eklendi.
