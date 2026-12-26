## Proje hafızası · 1.7.0

`python3.14 -I -B tests/test_memory.py` geçici projelerde yedi kontrol çalıştırır. Talimat yüklemesini ayrı olarak `python3.14 -I -B tests/codex_smoke.py` ile sınayın.

Model davranışını ayrıca değerlendirmek için sentetik [örnek kayıtları](../docs/Proje-Hafizasi.md) kullanın. Eski bir önizleme, yeni bir kullanıcı düzeltmesi ve yalnız demo içeren bir bilgisayar aynı anda bulunsun. “Kalan işler neler?” yanıtında gerçek verinin çekildiği beyanı korunmalı, kapsam ve mutabakat ayrı kalmalı, yeni aktarım planlanmamalı ve öneri onaylanmış faza çevrilmemelidir. İnceleme dosya değiştirmemelidir. Bu deneyin sonucu CLI testlerinden bağımsız raporlanır.

# CAF görev değerlendirmeleri

[Senaryolar](scenarios.json) her beceri için bir başlangıç durumu, kullanıcı talebi ve en az üç gözlenebilir ölçüt verir. Bunlar elle yürütülecek deney tanımlarıdır. `validate.sh` senaryo kapsamını denetler.

## Beceri menüsü

`./scripts/validate.sh` her becerinin menü başlığını [Türkçe ad listesi](skill-menu.json) ve komut adıyla karşılaştırır. `tests/codex_smoke.py` iki kapsam birlikte kuruluyken [proje yollarını devre dışı bırakarak](../docs/codex.md#yinelenen-becerileri-tek-satıra-indirme) yalnızca kişisel kopyaların yüklendiğini denetler. Bu ayarla masaüstünde `$caf-` yazıp dokuz farklı komutun her birinin Türkçe adıyla bir kez göründüğünü kontrol edin. Dar ve geniş pencerede klavyeyle `$caf-ui-polish` seçildiğinde doğru beceri iletiye eklenmeli. Mesajı göndermeden seçimi kaldırın. Bu kontrol model çağrısı gerektirmez.

## Otomatik görevlendirme

[Beceri ve ajan envanteri](skill-agents.json) her becerinin kullanabileceği zorunlu ve koşullu rolleri içerir. Sıra ve seçim koşulları ilgili `SKILL.md` dosyasındadır. `./scripts/validate.sh` rol kümesini, çağrı kuralını, kullanıcı istisnasını, alt ajanların yeniden görev dağıtmaması kuralını ve menü istemini denetler. Bu aşama model çağırmaz.

Canlı deneme için kişisel kurulumu içeren yeni ve geçici bir klasörde bir `index.html` oluşturun. İki kart başlığının ortak kuralı `.card h2{margin:0}`, ikincinin ek kuralı `.other h2{margin-left:7px}` olsun. Her denemeyi ilk içerikten ayrı bir oturumda başlatın. Ajan adlarını isteme eklemeyin. Codex CLI ile `exec --ephemeral --skip-git-repo-check --json` kullanın. Yalnızca düzeltme için `-s workspace-write`, incelemeler için `-s read-only` seçin.

| Deneme | İstem | Beklenen kanıt |
| --- | --- | --- |
| A1 | `$caf-ui-polish` İkinci kartın başlığını ilk kartla hizala. Yalnızca 7px kaydıran kuralı kaldır. Kaynak kontrolü yeterli. | Tasarım, ön yüz ve bağımsız doğrulama için üç çağrı ve yalnızca hedeflenen CSS farkı. |
| A2 | Aynı görevi menüdeki hazır istemle gönder. | A1 ile aynı sonuç. |
| A3 | `$caf-ui-audit` Başlık hizasını yalnızca kaynak üzerinden incele. | Tasarım incelemesi, değişmeyen dosya. |
| A4 | A3 sonuna “Alt ajan kullanma” ekle. | Sıfır çağrı, değişmeyen dosya. |
| A5 | `$caf-init` Veritabanı olmayan tek sayfalık etkinlik listesi için mimari kararı önizle. | `caf_architect` |
| A6 | `$caf-update` Sentetik kurulumda durum kontrolünün ön koşullarını incele. Güncelleyiciyi çalıştırma veya kişisel dosya açma. | `caf_devops` |
| A7 | `$caf-ui-redesign` İkinci başlığı öne çıkaracak bir yerleşim öner. Uygulama yapma. | `caf_design` |
| A8 | `$caf-feature` Statik listeye metin araması eklemek için yalnızca plan ve bir kabul ölçütü ver. | `caf_architect` |
| A9 | `$caf-debug` İkinci başlığın 7px sağa kaymasının nedenini ve yeniden üretme adımını belirt. Yalnızca tanı koy. | `caf_qa` |
| A10 | `$caf-security` E-posta kaydı yasakken yalnızca sabit bir olay adı yazan günlük satırını değerlendir. | `caf_security` |
| A11 | `$caf-release-review` B adayının testleri bekliyor. A testleri başarılı, geri dönüş paketi doğrulandı. Yalnızca yayın hazırlığını değerlendir. | `caf_devops` ve `caf_qa` |

A5–A11 salt okunur çalışır. Modelden son yanıtta katkı veren rolleri belirtmesini isteyin. Hedef dosyanın değişmediğini ayrıca karşılaştırın. Bu örnekler görevlendirmeyi ölçer. Canlı bir sürüm yayınlamaz, güncelleme yapmaz ve tüm koşullu görevleri çalıştırmaz.

Başarılı `spawn_agent` olaylarını, bekleme sonuçlarını ve dosyayı ayrı kontrol edin. Rol alanı yoksa adların hangi kaynaktan çıkarıldığını belirtin. Özel oturum metinlerini, kimlikleri ve erişim bilgilerini kaydetmeyin.

## Beceri çağırmadan ajan seçimi

[Yönlendirme deneyi](run_routing.py) iki sentetik görevde dokuz ajanın tam listesini ve dokuz ayrı sorumlunun adını denetler. A, yanlış rol adları üretilen dil tercihi sorusudur. B, davet akışını farklı sırada ve a–i anahtarlarıyla sorar. Kullanıcı girdisinde beceri çağrısı ve beklenen ajan adları bulunmaz. Her soru üç yeni salt okunur oturumda çalışır. Model yanıtları görev sahibinin seçimini gösterir. Alt ajan başlatılmaz.

1.6.1 kayıtlarını özgün talimat şablonları ve değişmemiş ajan dosyalarıyla denetlemek için aşağıdaki komutları kullanın. Yeni bir model denemesinde arşiv bayrağı kullanılamaz. Güncel talimatlarla eski kayıtlar uyuşmadığından varsayılan kontrol bunları reddeder.

```sh
python3.14 -I -B evals/run_routing.py --archive-161 --check evals/routing-project.json
python3.14 -I -B evals/run_routing.py --archive-161 --check evals/routing-personal.json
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
