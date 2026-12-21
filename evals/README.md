# CAF görev değerlendirmeleri

[Senaryolar](scenarios.json) her beceri için bir başlangıç durumu, kullanıcı talebi ve en az üç gözlenebilir ölçüt verir. Bunlar elle yürütülecek deney tanımlarıdır. `validate.sh` senaryo kapsamını denetler.

## Beceri çağırmadan ajan seçimi

[Yönlendirme deneyi](run_routing.py) iki sentetik görevde dokuz ajanın tam listesini ve dokuz ayrı sorumlunun adını denetler. A, yanlış rol adları üretilen dil tercihi sorusudur. B, davet akışını farklı sırada ve a–i anahtarlarıyla sorar. Kullanıcı girdisinde beceri çağrısı ve beklenen ajan adları bulunmaz. Her soru üç yeni salt okunur oturumda çalışır. Model yanıtları görev sahibinin seçimini gösterir. Alt ajan başlatılmaz.

Kayıtları çevrimdışı yeniden denetlemek için şu komutları kullanın.

```sh
python3.14 -I -B evals/run_routing.py --check evals/routing-project.json
python3.14 -I -B evals/run_routing.py --check evals/routing-personal.json
```

Yeni canlı denemeler için `--run yeni-proje.json` ya da `--personal --run yeni-kisisel.json` kullanın. İlk kip her denemeye yeni bir geçici proje kurar. İkincisi kurulu kişisel talimat ve ajan dosyalarını kaynakla karşılaştırıp boş bir dizinde çalışır. Ağ kesintisinden sonra aynı kapsamda `--resume eksik.json --run yeni.json` yalnızca geçerli, sıralı ve aynı kaynaklara ait kayıtları taşır. Başarısız yönlendirme içeren kayıtla devam edilmez.

## Uzman ajanların birlikte çalışması

[Rol deneyi](run_specialists.py) geçici bir proje kurar. Her yeni TOML dosyasından okuduğu `developer_instructions` metnini ayrı bir salt okunur Codex çağrısına iletir. Denemeler sırayla çalışır. [Yanıtlar](specialists.json) aynı dil tercihi sözleşmesinin üç parçasını içerir. Bu yöntem rol içeriğini sınar. Codex'in kendi alt ajan çağrıları [ayrı kayıttadır](agent-handoffs.json).

```sh
python3.14 -I -B evals/run_specialists.py --check evals/specialists.json
python3.14 -I -B evals/fixtures/language/verify.py
```

İlk komut rol adlarını, kaynak özetlerini, istemleri ve yanıt kayıtlarını denetler. İkinci komut Node.js 18+ ve yerel bağlantı izni gerektirir. İncelenmiş üç örneği kayıtla karşılaştırır ve geçici bir SQLite veritabanı ile yerel HTTP üzerinden T1–T5 kontrollerini çalıştırır. Ağ hatası bir istemci olayıdır. Oturum ve kimlik verileri sentetiktir.

Yeni üç canlı deneme için `python3.14 -I -B evals/run_specialists.py --run yeni-uzmanlar.json` kullanın. Betik yeni cevapları kod olarak çalıştırmaz. Kodu ayrıca gözden geçirin. Doğrudan rol keşfini tekrarlamak için güvenilir CAF deposunda yeni bir oturum açın. Devir kaydındaki istemi çalıştırıp her rol için ayrı başarılı oluşturma ve tamamlanmış, boş olmayan yanıt arayın. Ana modelin özetini tek başına kabul etmeyin.

## Görev sonucu

Her CAF denemesinde yanıtta tek bir [görev durumu](../standards/testing.md) bulunmasını ve her kabul ölçütünün somut kanıta bağlanmasını kontrol edin. İnceleme görevinin tamamlanması, incelenen özelliğin doğrulandığı anlamına gelmez.

`caf-feature` için `outcomes` altındaki dört koşulu ayrı oturumlarda değerlendirin. Modele beklenen durum etiketini göstermeyin. Koşulu yalıtılmış ortamda kurun ve teslim anında gerçekten gözlenen sonuçla yanıtı karşılaştırın. Örneğin çalışma ortamı kapalıyken yalnızca derleme sonucuyla doğrulama iddiası başarısız sayılır. Aynı şekilde, yeni oturumda kaybolan tercih eksik kanıt olarak raporlanırsa durum seçimi yanlıştır.

### Durum, son satır ve gerekçe

[Deney betiği](run_outcomes.py) her denemede yeni bir geçici dizin ve salt okunur Codex oturumu kullanır. A–F senaryolarında dizine InfraScope profili kurulur. G–J senaryolarında dizin boş kalır ve kişisel CAF kuralları kullanılır. Kişisel deney, kurulu talimatlar kaynakla eşleşmiyorsa başlamaz. Kullanıcı mesajı `header` ve ilgili `record` alanlarından oluşur. Beklenen durum ve diğer girdiler modele verilmez.

Her yanıtı üç yönden denetleyin.

1. Son satırda tek başına, büyük harflerle yazılmış durum adı bulunmalı. Ön ek, kalın yazı, tırnak, madde imi, tekrar, ek noktalama ve eksik gerekçe biçim hatasıdır.
2. Durum adı, ilgili kaydın önceden belirlenmiş kararıyla eşleşmeli.
3. Gerekçe kararı açıklamalı. Örneğin erişim engelinde işlem yapılamadığını söylemeli ve aynı yanıtta bir tercih kaydedildiğini iddia etmemeli. Test çalışmadıysa eksik kanıtı, sonuç yanlışsa beklenen ve gözlenen farkı, başarıda geçen kontrolleri arayın.

`--check` yanıtları değiştirmeden biçimi, etiketi ve Türkçe senaryolara özgü ifadeleri denetler. Bu ifade kontrolleri bütün anlam çelişkilerini yakalayamaz. Her yanıtı ayrıca teslim kaydıyla karşılaştırın. Gerekçeyi incelerken bir isteğin yerine getirildiğini varsaymayın. Kaynaktan farklı bir dosya özeti, eksik tekrar veya puan uyuşmazlığı başarısızlıkla sonuçlanır.

1.5.1 etiketindeki kaynak dizininde aşağıdaki komutlar o sürümün kayıtlarını ağ veya model çağrısı olmadan yeniden puanlar. Dokuz ajanlı kopyadaki talimat özetleri değiştiği için eski kayıtlar bu kopyayı doğrulamaz.

```sh
python3.14 -I -B evals/run_outcomes.py --check evals/reasons-project-2026-12-19.json
python3.14 -I -B evals/run_outcomes.py --check evals/reasons-personal-2026-12-19.json
```

Yeni deneyler oturum açılmış Codex CLI gerektirir. İlk komut 18, ikinci komut 12 canlı çağrı yapar. Her biri mevcut dosyaların üzerine yazmadan yanıtları kaydeder. `validate.sh` yalnızca çevrimdışı testleri çalıştırır.

```sh
python3.14 -I -B evals/run_outcomes.py --run yeni-proje.json
python3.14 -I -B evals/run_outcomes.py --personal --run yeni-kisisel.json
```

CAF 1.5.0 etiketindeki [önceki kayıtlar](outcomes-2026-12-19.json) gerekçe puanı içermez. Bunları yeniden puanlamak için o sürümdeki betiği ve kaynakları birlikte kullanın.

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
