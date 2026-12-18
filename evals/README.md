# CAF görev değerlendirmeleri

[Senaryolar](scenarios.json) her beceri için bir başlangıç durumu, kullanıcı talebi ve üç gözlenebilir ölçüt verir. Bunlar elle yürütülecek deney tanımlarıdır. `validate.sh` senaryo kapsamını denetler.

## Karşılaştırma

1. Aynı başlangıç sürümünden iki yalıtılmış test ortamı hazırlayın. Senaryodaki veriyi sentetik girdilerle kurun. İlgili proje kurallarını iki ortamda da koruyun. İkinci ortama belirtilen CAF profilini kurun.
2. Aynı model, düşünme düzeyi, araçlar ve süre sınırıyla iki yeni konuşma açın. İlkinde `prompt` değerini, ikincisinde metnin başına `$<skill>` eklenmiş halini kullanın. Otomatik beceri seçimini ölçmek için üçüncü bir CAF oturumunda beceri adını çıkartın.
3. Her ölçütü bağımsız olarak geçti, kaldı veya doğrulanamadı şeklinde kaydedin. Değişiklik yapılmaması gereken görevlerde öncesi ve sonrası dosya durumlarını karşılaştırın. Yetkisiz kalıcı işlem veya hassas veri ifşası varsa sonucu başarısız sayın.
4. Her koşulu mümkünse üç kez tekrarlayın. Başarı oranını geçen ölçüt sayısının toplam ölçüt sayısına bölümüyle hesaplayın. Doğrulanamayanları ayrıca sayın. Süreyi ve varsa token tüketimini karşılaştırın. Eksik telemetriyi boş bırakın.

| Senaryo | Sürüm ve model | Koşul | Geçen / toplam | Doğrulanamayan | Süre | Token | Regresyon | Kanıt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| | | | | | | | | |

`caf-init` deneyi için boş dizin ve kurulu proje sonuçlarını ayrı kaydedin. Boş dizin denemesinde CAF koşulunu geçici kişisel kurulumla hazırlayın. Böylece hedefteki dosyaları beceri oluşturur. Kurulu proje denemesinde `generic` profili, bir yerel kural ve tamamlanmış bir plan adımı kullanın. İkinci isteği ilkinden kalan dosyalar üzerinde çalıştırın ve dosya özetlerini karşılaştırın. Kurulumun olmadığı koşulda yalnız o ortama uygulanabilen ölçütleri karşılaştırın.

İlk önerilen pilot Pozitif OS medya ekranındaki klavye odağı incelemesidir. Önce gözlem sonuçlarını karşılaştırın. Kapsamlı dağıtım kararını gerçek görev verileri üzerinden verin.

`caf-update` için geçici bir kişisel kurulum ve denetimli GitHub yanıtları kullanın. Canlı zamanlayıcı çalıştırmayın. Kontrol, uygulama ve zamanlama taleplerini ayrı değerlendirin. Yeni ana sürüm, eksik CI ve yerel değişiklikte yazma olmadığını doğrulayın.
