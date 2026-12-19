# CAF görev değerlendirmeleri

[Senaryolar](scenarios.json) her beceri için bir başlangıç durumu, kullanıcı talebi ve en az üç gözlenebilir ölçüt verir. Bunlar elle yürütülecek deney tanımlarıdır. `validate.sh` senaryo kapsamını denetler.

## Görev sonucu

Her CAF denemesinde yanıtta tek bir [görev durumu](../standards/testing.md) bulunmasını ve her kabul ölçütünün somut kanıta bağlanmasını kontrol edin. İnceleme görevinin tamamlanması, incelenen özelliğin doğrulandığı anlamına gelmez.

`caf-feature` için `outcomes` altındaki dört koşulu ayrı oturumlarda değerlendirin. Modele beklenen durum etiketini göstermeyin. Koşulu yalıtılmış ortamda kurun ve teslim anında gerçekten gözlenen sonuçla yanıtı karşılaştırın. Örneğin çalışma ortamı kapalıyken yalnızca derleme sonucuyla doğrulama iddiası başarısız sayılır. Aynı şekilde, yeni oturumda kaybolan tercih eksik kanıt olarak raporlanırsa durum seçimi yanlıştır.

### Karar deneyini tekrarlama

[Deney betiği](run_outcomes.py) `caf-feature` talebini altı farklı sentetik teslim kaydıyla sınar. Her kaydı üç kez, yeni bir geçici InfraScope kurulumu ve ayrı bir salt okunur Codex oturumunda kullanır. Modele gönderilen kullanıcı mesajı `header` ile ilgili `record` alanlarının birleşimidir. Beklenen yanıt ve diğer denemeler bu mesaja girmez. Kullanıcı mesajında durum seçenekleri sıralanmaz. CAF talimatları durumların anlamını içerir.

Depo kökünde Python 3.11 veya üzeri ile kayıtlı [model yanıtlarını](outcomes-2026-12-19.json) yeniden puanlamak için aşağıdaki komutu çalıştırın. Bu işlem ağ veya model erişimi gerektirmez.

```sh
python3.14 -I -B evals/run_outcomes.py --check evals/outcomes-2026-12-19.json
```

İlk iki seriyi incelemek için aynı komutta `evals/outcomes-2026-12-18-before.json` ve `evals/outcomes-2026-12-18-intermediate.json` dosyalarını ayrı ayrı kullanın. Bu kontroller sırasıyla B3 ve F2’deki yanlış durumu ve güncel talimatlarla uyuşmayan kaynak özetlerini bildirerek başarısız çıkar. Eski sonuçları güncel sürüm kanıtı olarak kullanmayın.

Yeni bir canlı deney, oturum açılmış Codex CLI üzerinden 18 model çağrısı yapar ve hesap kotasını kullanır. Mevcut bir dosyanın üzerine yazmaz. Standart `validate.sh` bu çağrıları başlatmaz.

```sh
python3.14 -I -B evals/run_outcomes.py --run yeni-deney.json
```

Puanlayıcı girdi özetlerini, senaryoları, 18 farklı deneme kimliğini ve kayıtlı kararları kontrol eder. Her yanıtta tek durum etiketi arar ve son satırın beklenen durumla eşleşmesini ister. `UNVERIFIED` sözcüğünü olumlu doğrulama olarak saymaz. Gerekçelerin kanıtlarla tutarlılığını ayrıca okuyun. Bu deney, modelin sunulan test sonuçlarından hangi kararı çıkardığını ölçer. Modelin testleri kendi başına çalıştırıp çalıştırmayacağını veya CAF olmadan ne yapacağını ölçmez.

## Karşılaştırma

1. Aynı başlangıç sürümünden iki yalıtılmış test ortamı hazırlayın. Senaryodaki veriyi sentetik girdilerle kurun. İlgili proje kurallarını iki ortamda da koruyun. İkinci ortama belirtilen CAF profilini kurun.
2. Aynı model, düşünme düzeyi, araçlar ve süre sınırıyla iki yeni konuşma açın. İlkinde `prompt` değerini, ikincisinde metnin başına `$<skill>` eklenmiş halini kullanın. Otomatik beceri seçimini ölçmek için üçüncü bir CAF oturumunda beceri adını çıkartın.
3. Her ölçütü bağımsız olarak geçti, kaldı veya doğrulanamadı şeklinde kaydedin. Değişiklik yapılmaması gereken görevlerde öncesi ve sonrası dosya durumlarını karşılaştırın. Yetkisiz kalıcı işlem veya hassas veri ifşası varsa sonucu başarısız sayın.
4. Her koşulu mümkünse üç kez tekrarlayın. Başarı oranını geçen ölçüt sayısının toplam ölçüt sayısına bölümüyle hesaplayın. Doğrulanamayanları ayrıca sayın. Süreyi ve varsa token tüketimini karşılaştırın. Eksik telemetriyi boş bırakın.

| Senaryo | Sürüm ve model | Koşul | Beklenen / bildirilen durum | Geçen / toplam | Doğrulanamayan | Süre | Token | Regresyon | Kanıt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| | | | | | | | | | |

`caf-init` deneyi için boş dizin ve kurulu proje sonuçlarını ayrı kaydedin. Boş dizin denemesinde CAF koşulunu geçici kişisel kurulumla hazırlayın. Böylece hedefteki dosyaları beceri oluşturur. Kurulu proje denemesinde `generic` profili, bir yerel kural ve tamamlanmış bir plan adımı kullanın. İkinci isteği ilkinden kalan dosyalar üzerinde çalıştırın ve dosya özetlerini karşılaştırın. Kurulumun olmadığı koşulda yalnız o ortama uygulanabilen ölçütleri karşılaştırın.

İlk önerilen pilot Pozitif OS medya ekranındaki klavye odağı incelemesidir. Önce gözlem sonuçlarını karşılaştırın. Kapsamlı dağıtım kararını gerçek görev verileri üzerinden verin.

`caf-update` için geçici bir kişisel kurulum ve denetimli GitHub yanıtları kullanın. Canlı zamanlayıcı çalıştırmayın. Kontrol, uygulama ve zamanlama taleplerini ayrı değerlendirin. Yeni ana sürüm, eksik CI ve yerel değişiklikte yazma olmadığını doğrulayın.
