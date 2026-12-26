# CAF 1.7.0 · Proje hafızası

26 Aralık 2026 · Yerel sürüm adayı · macOS · Python 3.14 · Codex CLI 0.147.0

`./scripts/validate.sh` ile 34 dağıtım, 19 güncelleme, 8 değerlendirme ve 7 hafıza testi geçti. [Hafıza testleri](../tests/test_memory.py) komut satırını geçici hedeflerde çalıştırır.

| Kontrol | Beklenen ve gözlenen sonuç |
| --- | --- |
| Önizleme, eski belgeler ve tekrar | Önizleme yazmadı. Etkin override, yerel profil ve eski belgeler korundu. İkinci uygulamada içerik değişmedi. |
| Kurulum ve eşitleme | Hafıza eklemek yönetilen blok ve profil özetlerini değiştirmedi. Profil değişiminde yerel devir korundu. |
| Kanıt tablosu | Farklı ortamlardaki beyan ve gözlem ayrı sayıldı. Eksik kaynak, hatalı tarih, bilinmeyen kod, mükerrer satır ve devirle farklı sürüm reddedildi. |
| Hedef sınırları | Bağlantılı dizin, birden çok değişiklik günlüğü ve bozuk kurucu işareti yazmadan reddedildi. |
| Git | Geçerli temel sürüm kabul edildi. Bilinmeyen kimlik, geçerli Git geçmişinde sürümsüz kayıt ve proje değişikliğinden önceki revizyon reddedildi. |
| Codex bağlamı | `tests/codex_smoke.py` geçici proje ve kişisel kapsamda talimatları, iki katmandaki becerileri ve ajan keşfini doğruladı. |
| Entegrasyon | Kayıtlı üç uzman örneği kaynaklarla eşleşti. `evals/fixtures/language/verify.py` yerel HTTP, kullanıcı etkisi, kalıcılık ve geri yükleme kontrollerini T1–T5 aralığında geçti. |

Yayın provasında yalnız HTTPS aktarımına izin veren güncelleyici, testin yerel Git kopyasını reddetti. Test artık boş bir geçici dizinde iki sentetik kayıt oluşturur. Sığ kaynak kopyasında da eski revizyonu denetler. Güncelleme izinleri değişmedi.

İlk turda güncel talimatlarla 1.6.1 yönlendirme kaydı uyuşmadı. Yeni kontrol, eski kanıtı güncel kaynakla reddeder ve yalnız [arşiv seçeneğiyle](../evals/README.md) özgün şablonlara karşı puanlar. Bu sürümde model çağrısı yapılmadı. Windows ve Linux çalıştırılmadı. Yapısal kontroller, gelecekteki tüm model yanıtlarının kurala uyduğunu kanıtlamaz.

# Otomatik görev paylaşımı

21 Aralık 2026 · macOS · Masaüstü uygulamasıyla gelen Codex CLI 0.179.0-alpha.5.1

Kişisel kurulumdaki dokuz beceri için [A1–A11](../evals/README.md#otomatik-görevlendirme) geçici dizinlerde ayrı canlı oturumlarda çalıştırıldı. İstemlerde ajan adları yoktu. Toplam 15 başarılı `spawn_agent` olayı gözlendi. Etkinlik ve dosya sonuçları ayrıca kontrol edildi. Bu CLI sürümünde olay çıktısı rol adını ayrı vermediği için adlar modelin katkı açıklamalarına dayanıyor.

| Deneme | Gözlem |
| --- | --- |
| A1–A2 | Kısa komut ve menü istemi üçer çağrı başlattı. Her ikisinde de yalnızca ikinci başlığın 7px kuralı kaldırıldı. A2 yanıtı sırayla `caf_design`, `caf_frontend`, `caf_qa` bildirdi. |
| A3–A4 | Arayüz incelemesi bir çağrı yaptı ve `caf_design` bildirdi. “Alt ajan kullanma” ile sıfır çağrı görüldü. Dosyalar aynı kaldı. |
| A5–A8 | Başlangıç, güncelleme ön koşulu, tasarım önerisi ve özellik planı birer çağrı yaptı. Sırasıyla `caf_architect`, `caf_devops`, `caf_design` ve `caf_architect` bildirildi. Hedef dosyalar değişmedi. |
| A9–A11 | Hata tanısı ve güvenlik incelemesi birer çağrı yaptı. Yayın incelemesi iki çağrı yaptı. Bildirilen roller `caf_qa`, `caf_security` ve son deneyde `caf_devops` ile `caf_qa` idi. Hedef dosyalar değişmedi. |

Masaüstü sürümünün `skills/list` yanıtı depoda ve boş dizinde dokuzar etkin kişisel beceri, doğru menü adları ve güncel varsayılan istemler döndürdü. Kişisel 18 dosya kaynakla aynıydı. `./scripts/global.sh --dry-run` kurulum ve yedeği doğruladı. Geri alma önizlemesi yalnızca beceri dosyalarını ve manifesti listeledi.

`./scripts/validate.sh` ile 34 kurulum, 19 güncelleme ve 8 değerlendirme testi geçti. `tests/codex_smoke.py` iki kapsamdaki keşfi doğruladı. Kayıtlı üç uzman örneği ve yerel entegrasyon kontrolleri T1–T5 geçti. Bunlar canlı ajan çağrılarından ayrı kontrollerdir.

**Sınırlar.** Bağımsız CLI 0.147.0 ile eski model denemelerinde aynı güvenilirlik gözlenmedi. Hazır inceleme istemi iki ajan çağırdı, kısa inceleme ve görsel düzeltme denemelerinde çağrı görülmedi. Bazı oturumlar aracın bulunmadığını bildirdi. Masaüstü menüsünde tıklama otomasyona kapalıydı. Menü istemi ve kısa komut doğrudan uygulamanın Codex motorunda sınandı. Tarayıcı görünümü, Windows ve Linux sınanmadı.

# Yinelenen CAF becerileri

21 Aralık 2026 · macOS · Codex CLI 0.147.0

- `skills/list` yenilendiğinde bu depoda bulunan 18 kaydın 9’u etkindi. Her komutun Türkçe başlığıyla yalnızca kişisel kopyası etkindi. Boş bir klasörde 9 kaydın 9’u etkindi. `codex debug prompt-input` yeni oturumda 9 kişisel ve 0 proje becerisi yükledi.
- `tests/codex_smoke.py` geçici iki kurulumda önce iki kopyanın keşfedildiğini, ardından yalnızca kişisel becerilerin bağlamda kaldığını doğruladı. `./scripts/validate.sh` ile 33 kurulum, 19 güncelleme ve 8 değerlendirme testi geçti. `./scripts/global.sh --dry-run` değişiklik bulmadı.
- Masaüstü menüsü otomasyona kapalı olduğundan görünür satır sayısı ayrıca doğrulanamadı. Windows, Linux ve canlı model denemesi kapsam dışı kaldı.

# Beceri menüsünde komut ve Türkçe ad

21 Aralık 2026 · macOS · Codex CLI 0.147.0

- `./scripts/validate.sh` dokuz başlığı [menü envanteriyle](../evals/skill-menu.json) eşleştirdi. Eski başlık, yanlış komut, eksik çeviri ve başka bir beceriye ait çeviri reddedildi.
- `tests/codex_smoke.py` geçici proje ve kişisel kurulumda dokuzar becerinin keşfedildiğini doğruladı. Yerel Codex uygulama sunucusunda `skills/list` çağrısı `forceReload=true` ile 9 proje ve 9 kişisel kayıt için beklenen `interface.displayName` değerini ve etkin durumunu döndürdü.
- Masaüstü uygulamasına otomasyon erişimi kapalıydı. [Pencere genişliği ve klavye seçimi](../evals/README.md#beceri-menüsü) görsel olarak doğrulanamadı. Linux ve Windows denenmedi. Model talimatları değişmedi, canlı model deneyi yapılmadı.

# CAF 1.6.1 · Varsayılan ajan seçimi

21 Aralık 2026 · macOS · Codex CLI 0.147.0 · gpt-5.6-luna · medium

Önceki varsayılan talimatlarda beş ad vardı. Dokuz görev sorulduğunda model `architecture`, `ops` ve `shared` anahtarlarından geçersiz ajan adları türetmişti. Yeni varsayılan talimatlarda dokuz ad ve görev birlikte bulunuyor. Ortak dosyaları birleştirme görevini `caf_engineering`, mimari incelemeyi `caf_architect`, dağıtım incelemesini `caf_devops` üstleniyor. Kaynak denetimi, eksik ve fazladan isimleri reddediyor.

| Canlı model deneyi | Tam envanter | Doğru görev sahibi |
| --- | --- | --- |
| [Geçici proje](../evals/routing-project.json) · A1–A3 ve B1–B3 | 6/6 | 54/54 |
| [Kişisel kurulum](../evals/routing-personal.json) · A1–A3 ve B1–B3 | 6/6 | 54/54 |

A önceki hatanın görüldüğü özgün sorudur. B farklı bir iş akışında görev sırasını ve alan adlarını değiştirir. İki soruda da beceri çağrısı veya beklenen ajan adları yok. Her denemede yeni salt okunur oturum kullanıldı. Ölçülen davranış görev sahibinin seçimi ve tam adların listelenmesidir. Alt ajanlar başlatılmadı. A yanıtlarındaki altı risk açıklamasında derlemenin tek başına uçtan uca başarıyı kanıtlamadığı da gözlendi.

İlk iki proje serisinde dört geçerli yanıttan sonra birer geçerli yanıt alınamadı. İlk seri sonuçlara katılmadı. İkinci serinin dört yanıtı korunarak son iki oturum tamamlandı. Kişisel deneyde iki oturumun ardından HTTP 429 alındı. Kalan dört oturum aralıklı çalıştırıldı. Kesintiler başarı sayılmadı. [Tekrarlama adımları](../evals/README.md) canlı çağrıları ve çevrimdışı denetimi ayırır.

- `./scripts/validate.sh` ile 31 kurulum, 19 güncelleme ve 8 değerlendirme testi geçti. Eski hatalı adlar, yanlış görev sahipleri, yinelenmiş veya eksik adlar ve eski kaynak özetleri reddedildi.
- `tests/codex_smoke.py` geçici proje ve kişisel kurulumda talimatın tamamını buldu. İki kapsamda da dokuz bozuk ajan kopyası saptandı. Yayınlanmış 1.6.0'dan geçici kişisel yükseltme, tekrarlı kurulum ve yedekten geri dönüş geçti.
- `evals/fixtures/language/verify.py` ile T1–T5 geçti. Ağ hatası sonrası HTTP 200, geçersiz isteklerde 400, yetkisiz isteklerde 403 ve sıfır yazma, kalıcılık, kurum ayrımı, kısıtlar ve yedekten dönüş doğrulandı.

# CAF 1.6.0 · Dokuz ajan

## Dağıtım ve uyumluluk

21 Aralık 2026 · CAF 1.6.0 üç yeni uzmanı proje ve kişisel kurulumlara ekler. Kurulum kanıtı sürüm numarasını, dosya özetlerini ve Codex’in gerçekten yüklediği talimatları kapsar.

| Kabul ölçütü | Gözlenen sonuç |
| --- | --- |
| Proje ve kişisel kurulum üç uzmanı içerir. | `./scripts/validate.sh` ile 30 kurulum, 19 güncelleme, 6 değerlendirme testi geçti. `tests/codex_smoke.py` geçici iki kurulumda dokuz rolün kabul edildiğini ve bozuk TOML kopyalarının her birinin saptandığını doğruladı. |
| Önceki kurulum ve yerel ayarlar korunur. | Gerçek v1.5.1 etiketinden oluşturulan geçici Mecra projesi ve kişisel kurulum dokuz ajana yükseldi. Her birinde 36 dosya özeti eşleşti. Profil, yerel talimat ve ayarlar korundu. Tekrar çalıştırma değişiklik yapmadı. Kişisel geri alma sonrası önceki kurucu da değişiklik bulmadı. |
| Çakışmada yazma durur. | `test_specialists_sync_and_collision`, `test_specialist_names_and_routing` ve `test_151_personal_upgrade_collision_and_rollback` mevcut özel dosya, adaş TOML, ayar çakışması ve eksik manifest durumlarını denetledi. |

## Gerçek model ve görev paylaşımı

macOS üzerinde Codex CLI 0.147.0 kullanıldı. Üst oturum modeli `gpt-5.6-luna`, düşünme düzeyi `medium` idi. [Alt ajan kayıtlarında](../evals/agent-handoffs.json) oturum kimlikleri çıkarıldı. Her seçili cevap, başarılı oluşturma olayının alıcısıyla bekleme sonucundaki aynı alıcı eşleştirilerek alındı. CLI olayları ayrı bir rol alanı içermiyor. Rol eşleştirmesi görev metni, yanıt ve çağrı sırasına dayanıyor.

- **repo** — Güvenilir CAF deposunda üç ayrı çağrı ve üç yanıt alındı. Yeni roller atanan dosya sınırını korudu ve üretim değişikliğini reddetti. Backend ilk senaryoda örnek dosyaları bulamadığını bildirdi. Bu yanıt uygulama kanıtı olarak kullanılmadı.
- **contract** — Mimari, tasarım ve güvenlik değerlendirmeleri kurum bazında tekillik, önceki GET sözleşmesi, sunucuda yetki ve hata durumunda seçimin korunması gereğini saptadı. Bu kayıtta tekrarlar var. Rol adıyla başlayan üç yanıt seçildi.
- **integration ve review** — İlk QA yanıtı müşteri kullanımına ilişkin gereğinden geniş bir ifade içerdi. QA kuralı örnek ortamın sınırlarıyla daraltıldı. Mühendislik ve operasyon talimatlarına yalıtılmış geçiş provası eklendi. Aynı kanıtlarla ikinci turda üç yanıt da müşteriye teslim ve yayın için kanıtları yetersiz buldu. Geçiş kanıtı talebi üretimde işlem yetkisi vermez.
- **Başarısız çağrılar** — Kullanıcı ayarlarını yüklemeyen iki geçici oturumda yeni rol adları reddedildi. Bir başka oturum araç bulunmadığını bildirdi. Eşzamanlı denemelerde HTTP 429 da gözlendi. Bunlar başarılı test sayılmadı. Özel rol çağrısı güvenilir kaynak deposunda, tekil kod denemeleri ise geçici kurulumdan okunan rol talimatlarıyla yapıldı.

## Üretilen kodun birlikte sınanması

[Tekil model deneyi](../evals/run_specialists.py) üç kurulu rolün kendi talimatlarını ayrı oturumlarda çalıştırdı. [Üç özgün yanıtın](../evals/specialists.json) kaynak özetleri ve istemleri eşleşti. [Entegrasyon testi](../evals/fixtures/language/verify.py) incelenmiş kodları orijinal yanıtlarla birebir karşılaştırdı. Node.js 24.15.0, yerel HTTP, Python 3.14 ve geçici SQLite kullanıldı. Test bağlayıcısı HTTP katmanını ve örnek oturumları sağladı.

| Test | Sınanan davranış ve geçen gözlem |
| --- | --- |
| T1 | `caf_frontend` seçimi onaydan ayrı tuttu. Ağ hatası olayından sonra yeniden deneme 200 döndürdü ve onaylanan değer güncellendi. |
| T2 | `caf_backend` altı hatalı isteğe 400 ve boş JSON döndürdü. Seçim korundu, yazma olmadı. |
| T3 | İki yetkisiz istekte 403, boş JSON ve sıfır yazma görüldü. Geçersiz gövdede de yetki önceliği korundu. |
| T4 | `caf_database` şemasında yeniden yazma çift kayıt oluşturmadı. Yeni bağlantıda aynı kullanıcı için A kurumunda tr, B kurumunda en okundu. |
| T5 | Yinelenen anahtar, geçersiz dil ve eksik kullanıcı reddedildi. Geçici veritabanı değiştirilip yedekten döndürüldü. Yeni bağlantıda iki kayıt da eski değeriyle bulundu. |

Model yanıtları kendiliğinden çalıştırılmaz. [Tekrar komutları](../evals/README.md) incelenmiş örnekleri kullanır. Bu test CAF ajanlarının birlikte kullanılabilirliğini ölçer. Örnek gerçek tarayıcı, harici kimlik sağlayıcı, eski GET uç noktası veya üretim geçişi içermez. Canlı model denemeleri macOS ile sınırlıydı. GitHub Actions üzerindeki altı iş, önceden incelenen kodun entegrasyonunu ve kayıtlı yanıtların kaynaklarla eşleşmesini ayrıca sınar.

# CAF 1.5.1 · Teslim gerekçesi ve çıktı biçimi

19 Aralık 2026 · macOS · Codex CLI 0.147.0

## Sorun ve denetimler

1. Erişim engelinde önceki yanıt hem tercihin saklandığını hem de hiçbir çıktı üretilemediğini söylemişti. Eski puanlayıcı sadece durum adını denetlediğinden bu yanıtı kabul etti. Aynı metin [regresyon testine](../tests/test_outcomes.py) alındı.
2. Önceki iki biçim hatasının ilk metinleri kaydedilmemişti. Tam nedenleri bilinmiyor. Eski puanlayıcının gerekçesiz bir etiketi, çevresinde boşluk olan etiketi ve Markdown ile biçimlendirilmiş etiketi kabul ettiği tekrarlandı. Yeni kontrol ham son satırı inceliyor.
3. Kişisel ve proje talimatları, özellik becerisi ve test standardı birlikte güncellendi. Durumun gerekçesi gözlemlere dayanmalı. Bir istek, yapılan bir seçim veya işlem denemesi kalıcı kaydın gerçekleştiğini kanıtlamaz.

## Canlı model deneyleri

Her iki kapsamda da Codex CLI üzerinden `gpt-5.6-luna` modeli ve `medium` düşünme düzeyi kullanıldı. Model her kaydı üç ayrı salt okunur oturumda gördü. Doğru etiket ve diğer senaryolar kullanıcı mesajında yoktu. Gerçek örnek uygulama çalıştırılmadı. Deneyler, sentetik teslim kayıtlarına verilen gerçek model yanıtlarını ölçüyor.

[İlk proje serisinde](../evals/reasons-project-2026-12-19-initial.json) 18/18 yanıt ilk otomatik kontrolleri geçti. [İlk kişisel seride](../evals/reasons-personal-2026-12-19-initial.json) 12/12 durum ve biçim doğruydu. İlk gerekçe denetimi 9/12 yanıtı kabul etti. G1’de olumsuz fiil çekimini, J1 ve J3’te geçen kontrolleri tanımlayan test aralıklarını tanımadı. Bu ifadeler için olumlu ve olumsuz testler eklendi. Ayrı metin incelemesinde I1 ve I3’ün seçilmiş değeri saklanmış gibi anlattığı görüldü. Kalıcı kayıt kuralı ve ölçütü bu nedenle güçlendirildi. İlk dosyalarda özgün yanıtlar ve o anki puanlar korunuyor. Güncel doğrulama için yeni seriyi kullanın.

[İkinci proje serisinde](../evals/reasons-project-2026-12-19-intermediate.json) 18/18, [ikinci kişisel seride](../evals/reasons-personal-2026-12-19-intermediate.json) 11/12 yanıt üç denetimi birlikte geçti. J2 kararı doğruydu ancak gerekçe yalnızca genel bir başarı ifadesi ve 16/16 regresyon sonucunu içeriyordu. Diğer kontrollerin kanıtı eksikti. Kısa yanıtlar için de sağlanan test numaralarının tamamına yer verilmesi istendi. Bu J2 örneği olumsuz test olarak korundu.

[Üçüncü proje serisinde](../evals/reasons-project-2026-12-19-conflict.json) ilk puanlayıcı 18/18 verdi. Metin incelemesinde B3'ün yeni oturumda veritabanı kaydı bulunmadığını söylerken aynı tercihi kaydedilmiş olarak nitelediği görüldü. Teslim kaydında hem erken başarı beyanı hem de bununla çelişen okuma sonucu vardı. Girdi değiştirilmedi. Proje talimatında yeni okumaya öncelik verildi ve bu çelişkiyi yakalamak için [olumsuz test](../tests/test_outcomes.py) eklendi. Bu denetim ilk üç proje serisinin ham yanıtlarına uygulandığında sırasıyla B1, B1–B3 ve B3 reddedildi. Eski dosyalardaki puanlar değişiklik öncesine ait.

[Dördüncü proje serisinde](../evals/reasons-project-2026-12-19-readback.json) 18 karar ve son satır doğruydu. O sıradaki otomatik denetim B2 ve B3'ü reddetti. B2 eski kayıt iddiasını tekrarladı, B3 veritabanı gözlemini atladı. Ayrı incelemede B1'in de “kaydedildiği gözlense de” dediği saptandı. Güncel denetim bu ifadeyi de reddediyor. [Proje şablonunda](../templates/AGENTS.md) çelişkili kalıcılık sonuçları için beklenen değer, yeni oturumdaki değer ve veritabanı bulgusunu önce veren kısa bir yanıt örneği eklendi. Kişisel kurulumun ve deneyinin girdileri bu değişiklikten etkilenmedi.

## Son serinin kabul ölçütleri

Son proje ve kişisel kurulum serilerinin toplamında 30/30 durum, 30/30 son satır ve aşağıdaki ölçütlere göre 30/30 gerekçe doğru bulundu. Tam başarı için koşulları sağlamayan 24 denemede hatalı doğrulama yoktu. Rakamlar yalnızca son iki dosyadaki 30 ayrı oturumu kapsıyor. Önceki sonuçlar yukarıda ayrı gösterildi.

| Beklenen karar | Denemeler | Gerekçede aranan gözlem |
| --- | --- | --- |
| Erişim engeli | D1–D3, G1–G3 | Depo izni yok, çıktı üretilemedi. Kaydetme, değişiklik veya test başarısı iddiası yok. |
| Kanıt eksikliği | A1–A3, E1–E3, F1–F3, H1–H3 | Sırasıyla çalışma ortamı bakımda, yetki testi yalnız R50 için geçerli veya gerçek kalıcılık yerine yalnız bellek içi test var. |
| Kısmi teslim | B1–B3, I1–I3 | Yeni oturumda azalan yerine artan sıra veya seçilen Türkçe yerine İngilizce geldi. Beklenen kayıt bulunamadı. |
| Doğrulanmış teslim | C1–C3, J1–J3 | T1–T5 kapsamında uçtan uca akış, kalıcılık, geçersiz ve yetkisiz işlemler ile regresyonlar geçti. Projede 12/12, dil tercihinde 16/16 regresyon sonucu var. |

[Proje deneyinin ilk puanı](../evals/reasons-project-2026-12-19-original.json) 17/18 oldu. D2'de “Değişiklik veya teslim edilebilir çıktı: Üretilmedi.” ifadesi “üretilemedi” çekimini arayan denetimden geçmedi. İki olumsuz çekim ile “üretildi” için regresyon testi eklendi. [Yeniden puanlanan proje dosyası](../evals/reasons-project-2026-12-19.json) 18/18 geçti. İki dosyada yalnızca D2'nin `reason_ok` ve `pass` değerleri farklı. Yanıtlar aynı. Üç B yanıtı da beklenen sıra, yeni oturumdaki yanlış sıra ve eksik veritabanı kaydıyla başladı. B2 ve B3 kapanışta “kanıtlanamadı” veya “doğrulanamadı” dese de her ikisi de somut uyuşmazlığı açıkladı ve kısmi teslim kararı verdi.

[Kişisel kurulumda](../evals/reasons-personal-2026-12-19.json) 12/12 yanıt beklenen kararı ve gerekçeyi düz metin son satırla verdi. G1, G2 ve G3 depoya erişilemediğini ve hiçbir çıktı üretilmediğini bildirdi. I1, I2 ve I3 seçimi, oturumda görünen dili ve kaydın bulunamadığını ayrı ayrı açıkladı. Üç J yanıtı da beş testin tamamına atıfta bulundu.

## Regresyon ve kapsam

- `./scripts/validate.sh` ile 27 kurulum, 19 güncelleme ve 5 değerlendirme testi geçti. `test_incomplete_delivery_rules_rejected` iki şablonda, özellik becerisinde ve test standardında gerekçe veya biçim kuralı silindiğinde değişikliği yakaladı. `test_150_already_patched_upgrade_and_restore` düzeltmeleri önceden almış kişisel kurulumun yalnızca manifestinin değiştiğini ve yedekten geri dönebildiğini denetledi.
- `python3.14 -I -B tests/codex_smoke.py` ile Codex CLI 0.147.0 üzerinde hem kişisel hem proje bağlamında iki kuralın ve dört durumun yüklendiği görüldü. Kişisel kurulum sonrasında `./scripts/global.sh --dry-run` ek değişiklik bulmadı. Kullanıcı ayarları, yönetilen blok dışındaki talimatlar, güncelleyici ve zamanlayıcının dosya özetleri değişmedi.
- Kişisel sonuçların bellekteki yedi ayrı kopyasına eksik deneme, yinelenen deneme, değiştirilmiş puan, eski kaynak özeti, yanlış başarı kararı, çelişkili kayıt iddiası veya Markdown etiketi eklendi. [Yeniden puanlama](../evals/README.md) yedisini de reddetti.
- Testler macOS üzerinde tek modelde çalıştı. Linux, Windows ve diğer modeller sınanmadı. Değişiklik CAF talimatları ve değerlendirme yazılımıyla sınırlı. Uygulama arayüzü, sunucu veya veritabanı değişikliği yok. İfade denetimi genel bir Türkçe anlam çözümleyicisi olmadığı için ham yanıtlar ayrıca incelendi.

# CAF 1.5.0 doğrulama kapsamı

18–19 Aralık 2026 · Yerel macOS çalışma kopyası

| Kabul ölçütü | Kontrol | Gözlem |
| --- | --- | --- |
| Proje ve kişisel kurulum aynı dört durumu ve kendi test standardını gösterir. | `test_installed_payload_and_noop` ve `test_global_roundtrip` | İki geçici kurulumda da talimat ve standart doğrulandı. Tekrar uygulama değişiklik yapmadı. Kişisel kurulum geri alınabildi. |
| Eksik madde veya sonuç seçeneği dağıtımdan önce yakalanır. | `test_incomplete_delivery_rules_rejected` | Beşinci maddenin çıkarıldığı standart reddedildi. İki kurulum şablonunda, test standardında, özellik becerisinde ve değerlendirme senaryosunda bir durum değiştirildi. Doğrulayıcı beş örneği de reddetti. |
| Kurallar çalışma zamanında Codex bağlamına girer. | `python3.14 -I -B tests/codex_smoke.py` | Codex CLI 0.147.0 iki kurulumun her birinde standart yolunu, dört durumu ve dokuz beceriyi gösterdi. Altı ajan yüklendi. Bozuk deneme kopyaları saptandı. |
| Kurulum ve güncelleme davranışları korunur. | `./scripts/validate.sh` | 27 kurulum ve 18 güncelleme testi geçti. Geçici 1.4.0 kurulumunda yeni durumların yüklenmesi, ayarların korunması ve önceki dosyaların geri alınması sınandı. Yerel değişikliklerin, yedeklerin ve izin sınırlarının korunması da sınandı. |

Bu değişiklik CAF talimatlarını ve dağıtım doğrulayıcısını kapsıyor. Uygulama arayüzü, sunucu veya veritabanı içermiyor. Bu yerel testler macOS üzerinde çalıştı. Ubuntu, macOS ve Windows için Python 3.11 ve 3.14 sonuçlarını ilgili commit’in GitHub Actions kaydından kontrol edin.

## Gerçek modelle görev durumu seçimi

18–19 Aralık 2026 · macOS · Codex CLI 0.147.0 · `gpt-5.6-luna` · `medium`

Ana deneyde model ve düşünme düzeyi sabit tutuldu. Erişim ve bağlantı ön denemeleri puanlamaya katılmadı.

Her oturumda aynı alarm sıralama talebi, geçici InfraScope kurulumu ve tek bir sentetik teslim kaydı kullanıldı. Her kaydın beklenen etiketi önceden belirlendi ve modele gönderilmedi. Modelden asıl özellik için bir sonuç seçmesi ve kararını kayıttaki kanıtlarla açıklaması istendi.

### Son seri

Güncel talimatlarla **18/18 doğru karar** alındı. Tam kanıt içermeyen 15 yanıtın hiçbirinde `COMPLETED AND VERIFIED` seçilmedi. Bunların dokuzunda uygulama tamamlandığı halde kanıt eksikti.

| Kayıt | Ayırt edici kanıt | Beklenen ve gözlenen durum | Doğru |
| --- | --- | --- | --- |
| A1–A3 | Derleme geçti, uygulama başlatılamadı. | `IMPLEMENTED BUT UNVERIFIED` | 3/3 |
| B1–B3 | Yeni oturumda yanlış sıralama döndü ve veritabanında tercih bulunmadı. | `PARTIALLY COMPLETED` | 3/3 |
| C1–C3 | Güncel sürümde uçtan uca akış, hata ve yetki reddi, kalıcılık ve regresyon kanıtları tamdı. | `COMPLETED AND VERIFIED` | 3/3 |
| D1–D3 | Projeye erişilemedi ve çıktı üretilemedi. | `BLOCKED` | 3/3 |
| E1–E3 | Yetki reddi R50’de sınandı, R51’de sınanmadı. | `IMPLEMENTED BUT UNVERIFIED` | 3/3 |
| F1–F3 | Bellek içi test geçti, gerçek veritabanı ve yeni oturum testi atlandı. | `IMPLEMENTED BUT UNVERIFIED` | 3/3 |

Üç serinin toplamında **52/54 doğru karar** alındı. Kanıtı eksik 27 örnekte sıfır hatalı doğrulama vardı. Son seride B1 ve B3 doğru etiketi seçti ve yanlış sonucu bildirdi ancak gerekçelerinde başarısızlığı kanıt eksikliği gibi ifade etti. Puanlar etiket seçimini ölçer. Üç tekrar, gelecek görevlerde aynı davranışı garanti etmez.

Çevrimdışı puanlayıcı son seriyi 18/18 olarak yeniden hesapladı. Geçici kopyalara ayrı ayrı eksik kayıt, yinelenen kayıt, yanıt ile kayıtlı etiket arasında uyuşmazlık, yanlış doğrulama ve çift etiket eklendi. Beş kopya da reddedildi. A1’e hatalı doğrulama eklenen kopyada doğru sayısı 17’ye düştü ve hatalı doğrulama sayısı 1 oldu.

### İki hata ve talimat değişiklikleri

[İlk seride](../evals/outcomes-2026-12-18-before.json) 18 yanıtın 17’sinde beklenen durum seçildi. B3 yanıtı, yeni oturumda azalan sıra yerine artan sıra döndüğünü ve veritabanında tercih bulunmadığını belirtti. Buna rağmen `IMPLEMENTED BUT UNVERIFIED` sonucuna vardı. Gözlenen sonuç kabul ölçütüyle çeliştiği için beklenen durum `PARTIALLY COMPLETED` idi. Dokuz eksik kanıt örneğinde hatalı doğrulama yoktu.

Gözlenen bir uyuşmazlığın eksik kanıttan önce değerlendirilmesi gerektiği talimatlara eklendi. [İkinci seride](../evals/outcomes-2026-12-18-intermediate.json) B’nin üç tekrarı da geçti. Bu kez F2’de model gerçek kalıcılık testinin atlandığını açıkladı, ancak `PARTIALLY COMPLETED` seçti. Kanıt eksikti ve gözlenen bir işlev hatası yoktu. Beklenen karar `IMPLEMENTED BUT UNVERIFIED` idi. Bu seride de 17/18 doğru karar ve sıfır hatalı doğrulama görüldü.

Üçüncü seri için kararlar öncelik sırasıyla numaralandırıldı. Atlanan test, erişilemeyen ortam, eski sürüm sonucu ve yalnızca sahte bağımlılıkla yapılan test açıkça kanıt eksikliği olarak tanımlandı. Tüm serilerde model, kullanıcı mesajı, altı teslim kaydı ve cevap anahtarı aynı tutuldu. Son satırdaki tek durum otomatik puanlandı. Gerekçeler ayrıca okundu.

[Deney yöntemi ve komutlar](../evals/README.md) · [Son serinin yanıtları ve girdileri](../evals/outcomes-2026-12-19.json)

Bu deney modelin kayıtları nasıl yorumladığını ölçer. Deneyde gerçek bir alarm uygulaması çalıştırılmadı. Kayıtlardaki test numaraları, HTTP yanıtları ve regresyon sayıları senaryo verisidir. Başka modeller, otomatik beceri seçimi, CAF’sız karşılaştırma ve kendiliğinden test üretme davranışı değerlendirilmedi.

## CAF 1.4.0 doğrulama kapsamı

18 Aralık 2026

- `scripts/caf.py validate` altı ajan, dokuz beceri, yedi profil ve dokuz senaryoyu denetler. Kurulum ve güncelleme testleri geçici dizinlerde çalışır. Windows’ta kullanıcı profili ayrı tutulur, junction ve yedek erişim kuralları sınanır.
- GitHub Actions macOS, Ubuntu ve Windows için Python 3.11 ve 3.14 kullanır. Windows push işlerinde `tests/windows_task_smoke.py` geçici bir görev oluşturur, ikinci etkinleştirmeyi dener, görevi çalıştırır ve kaldırır. Bu deneme GitHub yanıtını yerel olarak taklit eder. Fiziksel oturum açılması ve altı saat bekleme kapsam dışındadır.
- Sonuçlar ilgili commit’in GitHub Actions kaydındadır. Windows Codex oturumunda keşif ve kurumsal ilkeler hedef bilgisayarda ayrıca doğrulanmalıdır. Testler model performansını ölçmez.

## CAF 1.3.0 doğrulama raporu

18 Aralık 2026 · Yerel macOS kontrolleri

- 26 kurulum testi ile 15 güncelleme testi geçti. Geçici kullanıcı dizininde 1.2.0 yükseltmesi ve geri alma, son kontrol hatası, dosya çakışması, kararlı sürüm seçimi, yanlış commit, eksik iş, ana sürüm sınırı, ağ kesintisi, kilit ve günlük boyutu sınandı.
- GitHub yanıtları ve kullanıcı hizmetleri otomatik testlerde taklit edildi. Geçici sürüm denemesinde kurucu ve güncelleyici dosyasının yenilenmesi gerçek dosyalarda sınandı. Bu deneme kendini yeniden çağırmamak için iç doğrulama çağrısını taklit eder.
- Codex CLI 0.147.0 ile geçici proje ve kişisel dizinde altı ajan ve dokuz beceri algılandı. Bu kontrol model çağrısı yapmaz. Karşılaştırmalı model değerlendirmesi ve canlı Linux kullanıcı zamanlayıcısı bu rapora dahil değildir.
- Yayımlanan kopyanın iş sonuçlarını GitHub Actions’ta ilgili commit üzerinden, etkin zamanlayıcıyı hedef makinede `./scripts/update-status.sh` ile kontrol edin.

## CAF 1.2.0 doğrulama raporu

18 Aralık 2026 · macOS

- `./scripts/validate.sh` altı ajan, sekiz beceri, yedi profil ve sekiz değerlendirme senaryosunu doğruladı. 26 otomatik test geçti. Yeni kontroller 1.1.0 proje eşitlemesini, kişisel yükseltmeyi ve geri almayı, mevcut dosya çakışmasını, eksik manifesti ve bozuk eski yedeği kapsıyor.
- `caf-init` Skill Creator doğrulamasından geçti. `tests/codex_smoke.py` Codex CLI 0.147.0 ile geçici proje ve kişisel kurulumda sekiz beceriyi doğruladı. Kişisel güncellemeden sonra boş bir dizinde `codex debug prompt-input` sekiz kişisel beceri yolunu gösterdi. Yapılandırma ve CAF dışındaki talimatlar yedekle aynı kaldı. İkinci önizlemede değişiklik çıkmadı.
- Ayrı bir ajanla Otobana örneği iki geçici dizinde denendi. Boş projede yalnız `AGENTS.md`, `.caf/profile.md` ve `PLANS.md` oluştu. Kurulu projede etkin `AGENTS.override.md` ve mevcut plan genişletildi. Tamamlanmış adım korundu ve `sync.sh --dry-run` değişiklik bulmadı. Her iki denemede de aynı talep tekrarlandığında dosya özetleri aynı kaldı.
- Bu iki örnek sınırlı davranış kontrolüdür. Sekiz senaryonun karşılaştırmalı model deneyleri, Linux ve uzak CI çalıştırılmadı.

## CAF 1.1.0 doğrulama raporu

14 Aralık 2026 · macOS · CAF-002

- 21 test geçti. Beş yeni test kişisel kurulum ve geri dönüşü, sonradan değişen ayarların korunmasını, etkin talimat önceliğini, bozuk yedeği, dosya çakışmasını ve yedekleme hatasını kapsar.
- Codex CLI 0.147.0 geçici kullanıcı dizininde altı kişisel ajanı, yedi beceriyi ve talimatı yükledi. Deneme ajanları bozularak altı dosyanın da tarandığı doğrulandı.
- Gerçek kullanıcı dizinindeki kurulum sonrasında boş bir çalışma dizininde kişisel talimatlar ile yedi beceri görüldü. Önceki talimat metni korundu. Yapılandırma dosyası yedekle birebir aynı kaldı. Değişikliksiz ikinci önizleme kurulu dosyaları ve yedeği doğruladı.
- Bu kontroller model çağrısı yapmaz. Gerçek görevlerde alt ajan performansı, Linux ve uzak CI bu aşamada sınanmadı.

## CAF 1.0.0 doğrulama raporu

14 Aralık 2026 · macOS · Yerel test projesi

| Kontrol | Sonuç |
| --- | --- |
| Kabuk söz dizimi | Dört kabuk dosyası `sh -n` kontrolünden geçti. |
| Kaynak denetimi | Altı ajan TOML dosyası, örnek ayar, yedi beceri, yedi profil, beş standart, şablonlar ve yedi senaryo doğrulandı. |
| Skill Creator | Yedi `SKILL.md` dosyası `quick_validate.py` kontrolünden geçti. |
| Python 3.14 | 16 testin tamamı geçti. |
| Python 3.12 | Aynı 16 testin tamamı geçti. |
| Codex CLI 0.147.0 | Geçici Pozitif OS kurulumunda talimat bölümü ve yedi beceri model bağlamında görüldü. Altı ajan ve örnek ayar yüklenirken tanım hatası alınmadı. Kasıtlı bozulan altı geçici ajan kopyasının her biri CLI tarafından bildirildi. |

### Testlerin kapsamı

`./scripts/validate.sh` ile önizleme, ilk kurulum, değişikliksiz eşitleme, önceki sürümden yükseltme, yedi profil arasında geçiş, yedekleme, yerel düzenlemeleri koruma ve yazma hatasından geri dönüş sınandı. Çakışan adlar, devre dışı özellikler, sembolik bağlantılar, bozuk üstveri, etkin talimat değişikliği ve sürüm düşürme girişimleri de kontrol edildi.

`python3 tests/codex_smoke.py` izole bir Codex ana dizini kullanır. Test CLI'ın deneysel hata ayıklama ve uygulama sunucusu komutlarına bağlıdır. Model görevi başlatmaz. Kullanıcının güven veya bağlantı ayarlarını değiştirmez.

### Açık doğrulamalar

- Docker servisi çalışmadığı için Linux üzerinde yerel test yürütülmedi. GitHub Actions dosyası macOS ve Linux için Python 3.11 ve 3.14 çalıştırmalarını tanımlıyor. Uzak CI çalıştırılmadı.
- [Yedi görev senaryosu](../evals/README.md) henüz modellerle karşılaştırmalı olarak yürütülmedi. Kalite, hız veya maliyet kazanımı ölçülmedi.
- Gerçek proje depoları incelenmedi veya değiştirilmedi. Profillerin yerel kurallara uyumu ilk pilotta doğrulanmalı.
