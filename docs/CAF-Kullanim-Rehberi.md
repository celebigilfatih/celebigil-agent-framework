# CAF kullanım rehberi

**Çalışacağın projeyi Codex’te aç ve yeni bir sohbet başlat.** Bu rehber dokuz ajanlı CAF 1.7.0 içindir. Kişisel kurulumu tamamladıysan her görev için CAF deposunu açmana veya kurulum komutu çalıştırmana gerek yok.

### Önceki çalışmaya devam etmek

[Proje hafızasını](Proje-Hafizasi.md) eklediysen önce `PROJECT_BOOT.md` dosyasındaki sırayı izle. Bir durumu sorarken “Hangi ortamda, ne zaman ve hangi kanıtla doğrulandı?” diye belirtmen yeterli. Kayıtlar projeyle birlikte taşınır. Salt okunur bir inceleme dosyalara yazmaz.

### Yeni projeyi başlatmak

> $caf-init Otobana için ilk sürümü planla. Alıcılar ikinci el araçları marka ve fiyata göre filtreleyebilsin. Teknoloji henüz seçilmedi.

Boş projede `AGENTS.md` çalışma kurallarını, `.caf/profile.md` proje bilgilerini ve `PLANS.md` mimari önerisiyle aşamaları içerir. Kurulu profil ve yerel talimatlar korunur. Yalnız planı görmek istersen “Dosya yazmadan önizle” ekle.

### İlk mesajın

Pozitif OS üzerinde çalıştığını düşün. Kod değişmeden önce sorunu anlamak için şu mesajı Codex sohbetine yapıştır.

> $caf-ui-audit Medya kütüphanesinde uzun başlıkların okunması zor. Kartları 375 ve 1440 piksel genişlikte incele. Dosya değiştirme. En fazla üç bulgu seç. Her biri için ekran genişliğini ve önerdiğin düzeltmeyi yaz.

**Beklenen yanıt** her bulgunun hangi koşulda görüldüğünü açıklar. Codex ekranı açamadıysa bunu belirtmeli ve yalnızca koddan çıkardığı sonuçları ayırmalı.

### Kendi görevini nasıl yazarsın?

> [Ekran veya modül] içinde [hedef] istiyorum. [Korunacak davranış] aynı kalsın. [Örnek durum] ile doğrula. [İnceleme, plan veya çalışan değişiklik] teslim et.

Menüde `$caf-` yazınca komut ile Türkçe ad yan yana görünür. Örneğin `$caf-ui-polish · Görsel iyileştirme`. Aynı beceri iki kez görünüyorsa **Proje** bu projedeki kopyayı, **Yerel dosya** kişisel kurulumunu gösterir. Beceri adını yazmadan da Türkçe görev verebilirsin.

Önce gözlenen sonuçları ve eksik kanıtları açıkla. Son satıra yalnızca bir görev durumunu büyük harflerle ve biçimlendirmeden yaz. Tam teslim ve başarılı test kanıtları için COMPLETED AND VERIFIED, uygulaması bitmiş ancak gerekli test kanıtı eksik işler için IMPLEMENTED BUT UNVERIFIED kullanılır. Eksik işlev veya gözlenen hata varsa PARTIALLY COMPLETED, bir engel yüzünden hiçbir çıktı üretilemediyse BLOCKED seçilir. Her kabul ölçütünün test adımını ve gözlenen sonucunu kontrol et.

> Medya kartlarının başlıklarını hizala. Arama ve filtreler aynı kalsın. Uzun başlıkları telefonda kontrol et ve değiştirdiğin dosyaları yaz.

Belirli bir çalışma biçimi istiyorsan mesajın başına aşağıdaki adlardan birini ekle. Codex CLI’da [beceri listesini](https://learn.chatgpt.com/docs/build-skills) görmek için `/skills` kullanabilirsin.

### Hangi beceriyi seçmelisin?

| İhtiyacın | Sohbete yaz | Beklenen çıktı |
| --- | --- | --- |
| CAF sürümünü güncellemek | $caf-update | Kişisel kurulum ve zamanlayıcı durumu |
| Projeyi başlatmak | $caf-init | Kurallar, profil ve yol haritası |
| Ekranı incelemek | $caf-ui-audit | Öncelikli bulgular |
| Görsel ayrıntıları düzeltmek | $caf-ui-polish | Mevcut düzende iyileştirme |
| Ekran akışını değiştirmek | $caf-ui-redesign | Yeni düzen ve akış kontrolü |
| Özellik eklemek | $caf-feature | Çalışan özellik ve testler |
| Hatanın nedenini bulmak | $caf-debug | Tekrarlama adımları ve neden |
| Yetkileri değerlendirmek | $caf-security | Kurallar, kanıtlar ve eksikler |
| Yayına hazırlığı ölçmek | $caf-release-review | Gerekçeli yayın önerisi |

## Aynı ekran için üç farklı istek

Pozitif OS medya kütüphanesinde kartların sıkışık göründüğünü varsayalım. Hangi mesajı göndereceğin, ekranın ne kadar değişmesini istediğine bağlı. Üçünü art arda çalıştırman gerekmez.

### Sorunun kaynağını öğrenmek istiyorsan

> $caf-ui-audit Medya ekranında bir dosyayı bulup seçme akışını incele. Klavyeyle filtre panelini açıp kapatınca odağın nereye döndüğüne bak. Dosyaları değiştirme. Her bulgu için tekrar adımlarını ve kullanıcıya etkisini yaz.

**Sonucu değerlendirirken** “Kullanım zor” gibi genel bir ifadeyle yetinme. Hangi tuşa basıldığını, odağın nereye geçtiğini ve kullanıcının hangi adımda zorlandığını sor.

### Düzen doğruysa ve yalnızca kartlar sıkışıksa

> $caf-ui-polish Medya kartlarında başlık ile işlem düğmeleri arasındaki boşluğu düzelt. Mevcut PIDS bileşenlerini, renkleri, kart sırasını ve filtreleri koru. Tek ve üç satırlık başlıklarla 375 ve 1440 pikselde kontrol et. Değişen dosyaları ve kontrol sonuçlarını yaz.

**Düzeltmeden sonra** uzun başlık düğmelerin üstüne binmemeli. Seçili kart ayırt edilebilmeli ve kart işlemlerine klavyeyle erişilebilmeli.

### Filtrelerin yerini ve kullanımını değiştirmek istiyorsan

> $caf-ui-redesign Medya filtrelerini masaüstünde solda sabit, telefonda açılıp kapanan bir panelde göster. Aramayı, seçili medyayı ve liste görünümünü koru. Filtreyi temizlemeyi, sonuç bulunamamasını ve geri dönüşü test et.

**Yeni akışta** kullanıcı filtre panelini kapatıp açtığında seçimini kaybetmeden kaldığı yerden devam edebilmeli.

### İncelemeden sonra tek bir düzeltme istemek için

İnceleme sırasında odak kaybı doğrulanırsa aynı sohbette şu mesajla devam et.

> Yalnızca klavye odağıyla ilgili bulguyu düzelt. Panel kapanınca odak onu açan düğmeye dönsün. Diğer önerileri beklet. Önceki ve yeni davranışı aynı adımlarla karşılaştır.

## Özellik, hata, güvenlik ve yayın örnekleri

Aşağıdaki senaryoları kendi projenin ekran adları ve iş kurallarıyla uyarlayabilirsin. Beklenen sonuçları örnek kabul ölçütleri olarak kullan.

### InfraScope’ta alarm sıralaması eklemek

> $caf-feature Alarm listesine son görülme zamanına göre artan ve azalan sıralama ekle. Tarihi olmayan kayıtlar iki yönde de sonda kalsın. Aktif filtreleri koru. Farklı saat dilimleri ve eşit zamanlı kayıtlarla test et.

**Sıralamayı sınamak için** aynı güne ait 09.00 UTC ve 12.00 UTC+3 kayıtlarını kullan. İkisi aynı anı gösterir. Sayfayı yenilediğinde birbirlerine göre sıraları değişmemeli.

### Pozitif Intelligence’ta çift kaydı düzeltmek

> $caf-debug Bağlantı kesilip geri geldiğinde aynı özet iki kez işleniyor. Sahte verilerle önce hatayı yeniden üret, nedenini bul ve düzelt. Aynı özetin bir kez, iki farklı özetin ise ayrı ayrı işlendiğini test et. Canlı cihaza bağlanma.

**Hatanın giderildiğini görmek için** düzeltmeden önce başarısız olup sonrasında geçen testi iste. Hata tekrarlanamadıysa kesinleşen gözlemleri tahminlerden ayırmasını söyle.

### ThreatScope’ta rol değişikliğini incelemek

> $caf-security Rol değiştirme taslağını “yalnızca yönetici değiştirebilir” kuralına göre incele. Mevcut kodu ve testleri kullan. İzin verilen ve reddedilen işlemleri ayrı göster. Hassas değerleri paylaşma, dosya değiştirme ve canlı sisteme bağlanma.

**Eksik test ile kanıtlanmış ihlali ayır.** Yetkisiz bir isteğin reddedildiğini sınayan test yoksa bunu eksik olarak kaydet. Sistemin isteği kabul ettiğini söylemek için ayrıca kanıt gerekir.

### Mecra’da yayın kararı vermek

> $caf-release-review Mevcut dalın son commit’ini yayın adayı olarak değerlendir. Test sonuçlarının bu commit’e ait olduğunu doğrula. Rezervasyon verileri için yedek ve geri dönüş kanıtlarını incele. Eksikleri ve yayın önerini yaz. Etiket oluşturma veya yayın yapma.

**Yayın kararında** commit kimliğini ve açık kalan kontrolleri ara. Önceki sürümün başarılı testi bu sürüm için yeterli kanıt sağlamaz.

### Kişisel CAF güncellemesi

> $caf-update Kişisel CAF sürümünü kontrol et. Uygun kararlı sürüm varsa güncelle. Zamanlayıcı tercihimi koru.

Otomatik kontrolü açmak için “$caf-update Otomatik güncellemeyi etkinleştir” yaz. Kapatmak için “$caf-update Otomatik güncellemeyi kapat” yaz. Her iki işlem de kişisel kurulumu hedefler.

## Uzman ajanlarla işi paylaşmak

Beceriyi menüden seçip somut görevi gönder veya komutu mesajının başına yaz. Ajan adlarını yazman gerekmez. Ana ajan görevi bölüştürür, sonuçları bekler ve kimin ne yaptığını bildirir. Aşağıdaki sıra görevin kapsamına göre daralabilir.

| Beceri | Görev dağılımı |
| --- | --- |
| `$caf-init` | `caf_architect` mimariyi değerlendirir. Dağıtım kısıtları varsa `caf_devops` katılır. Belgeleri ana ajan hazırlar. |
| `$caf-update` | `caf_devops` işlem ve geri dönüş koşullarını inceler. Doğrulanmış güncelleyiciyi yalnızca ana ajan çalıştırır. |
| `$caf-ui-audit` | `caf_design` arayüzü inceler. Çalıştırılabilir akış varsa `caf_qa` bulguları sınar. Dosyalar değişmez. |
| `$caf-ui-polish` | `caf_design` ölçütleri belirler, `caf_frontend` uygular, `caf_qa` sonucu doğrular. |
| `$caf-ui-redesign` | Aynı üç ajan yeni akışı tasarlar, uygular ve sınar. Sözleşme değişiyorsa önce `caf_architect` inceler. |
| `$caf-feature` | İlgili katmanları `caf_frontend`, `caf_backend` ve `caf_database` üstlenir. Küçük bir değişikliği `caf_engineering` tek başına uygulayabilir. Risklere göre tasarım, mimari, güvenlik ve dağıtım incelemeleri eklenir. `caf_qa` birleşik sonucu sınar. |
| `$caf-debug` | `caf_qa` hatayı yeniden üretir. Düzeltme istendiğinde ilgili katmanın uzmanı uygular, aynı QA ajanı yeniden sınar. |
| `$caf-security` | `caf_security` yerel kanıtları inceler. Gerekirse `caf_qa` test kapsamını değerlendirir. |
| `$caf-release-review` | `caf_devops` geri dönüşü, `caf_qa` sürüm kanıtlarını ve gerekirse `caf_security` erişim değişikliklerini inceler. Yayın yapılmaz. |

“Alt ajan kullanma” yazarsan ana ajan tek başına çalışır. Beceri hakkında soru sormak, örnek komut alıntılamak veya becerinin kendiliğinden eşleşmesi bu kuralı tetiklemez. Görevlendirme mevcut izinleri genişletmez. Alt ajan aracı veya istenen rol kullanılamıyorsa ana ajan bunu bildirir.

### Hangi uzmana ne vermelisin?

| Ajan adı | Verebileceğin iş |
| --- | --- |
| caf_architect | İki mimari seçeneği ve eski sürümlerle uyumu karşılaştır. |
| caf_design | Görsel hiyerarşiyi ve klavye akışını incele. |
| caf_backend | API sözleşmesini, iş kurallarını ve sunucudaki yetki kontrollerini uygula. Geçersiz ve yetkisiz istekleri sına. |
| caf_frontend | Bileşenleri, istemci durumunu ve API bağlantısını uygula. Klavye kullanımını, hata ve yeniden deneme akışını sına. |
| caf_database | Şemayı, kısıtları, indeksleri ve geçiş dosyalarını hazırla. İzinli geçici veritabanında kalıcılığı ve geri dönüşü sına. |
| caf_engineering | Küçük bir özelliği uçtan uca uygula veya uzmanların çalışmalarını sana ayrılmış dosyalarda birleştir. |
| caf_qa | Kabul ölçütlerini bağımsız test et, eksikleri bildir. |
| caf_security | Yetkileri ve hassas verilerin nasıl işlendiğini incele. |
| caf_devops | Yayın adımlarını ve geri dönüş koşullarını değerlendir. |

> Dil tercihini katmanlara böl. caf_frontend seçim ve hata ekranını, caf_backend PUT /language isteğini ve yetki denetimini, caf_database kullanıcı ve kurum bazında tekillik kısıtını üstlensin. Önce sözleşmeyi netleştir. Her dosyaya tek sorumlu ata. caf_qa yeni oturumu, hatalı isteği ve yetkisiz erişimi bağımsız sınasın. Canlı veriye dokunma.

[Alt ajanlar](https://learn.chatgpt.com/docs/agent-configuration/subagents) ek süre ve kullanım gerektirebilir. Aynı dosyanın düzenlenmesini tek kişiye veya ajana ver.

### Mecra örneğiyle plan, uygulama ve kontrol

**Önce planı gör.** Bu aşamada dosya değişmesin istiyorsan sınırı açıkça yaz.

> Mecra’da harita ile liste arasında geçişte seçili ilan kayboluyor. caf_architect seçim bilgisinin nerede tutulduğunu, caf_design kullanıcının hangi adımda seçimi kaybettiğini incelesin. Sonuçları birleştir ve bir düzeltme planı sun. Kod yazma.

**Planı uygun bulduğunda** aynı sohbette uygulamaya geç.

> Planı uygula. Yalnızca caf_engineering ilgili dosyaları düzenlesin. Ardından caf_qa haritadan listeye geçişi, geri dönüşü ve filtrenin seçili ilanı gizlediği durumu bağımsız kontrol etsin. Başarılı, başarısız ve doğrulanamayan adımları ayrı yaz.

**Teslimi kontrol et.** Hangi dosya değişti, hangi test çalıştı, ne eksik kaldı? Eksikse “Mobil görünüm kontrol edilmemiş. Aynı akışı 375 pikselde dene ve sonucu ekle.” diye devam edebilirsin.

## Proje kuralları ve kurulum kontrolü

Windows’ta PowerShell adımları için GitHub deposundaki docs/GitHub-Kurulum-Promptu.md dosyasını kullan. Aşağıdaki kabuk örnekleri macOS ve Linux içindir. Bu sayfadaki terminal komutları yalnızca CAF kurulumunu kontrol etmek, güncellemek veya geri almak içindir.

### Hangi bilgi nerede durur?

| Kapsam | Nereye yazılır? | Örnek |
| --- | --- | --- |
| Tüm projeler | ~/.codex/AGENTS.md | Mevcut disk ve yedek kuralları |
| Tek proje | Proje kökündeki AGENTS.md | Tasarım sistemi ve test komutları |
| İsteğe bağlı profil | .caf/profile.md | Mecra’da rezervasyon kuralları |
| Tek görev | Codex sohbeti | Yalnızca kart hizasını düzelt |

[Proje talimatlarını](https://learn.chatgpt.com/docs/agent-configuration/agents-md) eklerken CAF’in yönettiği bölümün dışına yaz. Kişisel kurulum tüm projelere aynı profili atamaz. Model ve düşünme düzeyi tercihleri Codex ayarlarından gelir. CAF model seçimini değiştirmez.

### Bir beceri görünmüyorsa

Önce doğru proje klasöründe yeni bir sohbet aç. CLI’da `/skills` ile beceriyi ara. Hâlâ görünmüyorsa terminalde CAF deposunun yolunu kendi kurulumuna göre uyarlayıp bu iki satırı çalıştır.

```sh
cd ~/Dev/celebigil-agent-framework
./scripts/global.sh --dry-run
```

**“Değişiklik yok”** kurulu dosyalarla kaynakların uyumlu olduğunu gösterir. Aynı beceriyi iki kez görürsen kişisel kurulumla proje kopyasını karşılaştır. Dosya çakışması varsa yerel düzenlemeyi koru ve farkı incele.

### Güncelleme ve geri alma

Zamanlayıcı yalnızca doğrulanmış kararlı yayınları uygular. CAF kaynağını güncelledikten sonra önce yukarıdaki önizlemeyi incele. Beklediğin değişiklikler listeleniyorsa aynı dizinde `./scripts/global.sh --apply` çalıştır.

Geri almadan önce zamanlayıcıyı kapat. Geri dönüşü önce `./scripts/global.sh --restore --dry-run` ile incele. Son kurulumu geri almaya karar verirsen `./scripts/global.sh --restore --apply` kullan. Yedekler `~/.codex/caf-backups/` altında kalır. Bu işlem `config.toml` dosyasını değiştirmez.

**Yetkiyi açıkça belirt.** Commit, push ve canlıya yayın için hangi işlemlere izin verdiğini yaz. Bir yayın incelemesi dağıtım izni vermez. [CAF kurulum notları](https://github.com/celebigilfatih/celebigil-agent-framework#readme) daha ayrıntılı bilgi içerir.
