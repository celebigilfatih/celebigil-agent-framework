# Projeye başlarken

Önce etkin AGENTS talimatlarını, proje ilkelerini ve kabul edilmiş kararları oku. Güncel durumu ve son devri karşılaştır. Ardından planı, değişiklik günlüğünü, çalışma ağacını, ilgili kodu ve testleri kontrol et.

- İlkeler — [Anayasa](@constitution@) ve [kararlar](.caf/decisions.md)
- Uygulama — [Güncel durum](.caf/current-state.md) ve [son devir](.caf/session-handoff.md)
- Kapsam — [Yol haritası](@roadmap@), [değişiklikler](@changelog@) ve [açık konular](.caf/known-issues.md)

Amaç, kullanıcılar, doğrulanan komutlar ve geri dönüş adımları için proje belgelerine başvur. Tarih, ortam veya kaynak çelişirse belirsizliği kaydet. Kayıt bulunmaması işlemin yapılmadığını kanıtlamaz.

## Kayıt düzeni

Durum ve devir dosyalarındaki tek `<!-- CAF:revision pending -->` işaretinde `pending` yerine incelemeye temel olan tam Git kimliğini, Git yoksa `unversioned` yaz. Kaydedilmemiş değişiklikleri devirde ayrıca belirt. Durum tablosunda konu, ortam, durum, tarih (YYYY-MM-DD), kaynak ve bulgular bulunur. Konu ve ortam çifti tekildir. `reported` beyanı, `verified` doğrulanan gözlemi, `pending` eksik kanıtı, `failed` gözlenen hatayı, `conflict` uyuşmayan kaynakları gösterir. Kanıtı ve kalan işleri gözden geçirmeden sürümü ilerletme.
