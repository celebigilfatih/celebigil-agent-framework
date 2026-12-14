# CAF 1.0.0 doğrulama raporu

14 Aralık 2026 · macOS · Yerel test projesi

| Kontrol | Sonuç |
| --- | --- |
| Kabuk söz dizimi | Dört kabuk dosyası `sh -n` kontrolünden geçti. |
| Kaynak denetimi | Altı ajan TOML dosyası, örnek ayar, yedi beceri, yedi profil, beş standart, şablonlar ve yedi senaryo doğrulandı. |
| Skill Creator | Yedi `SKILL.md` dosyası `quick_validate.py` kontrolünden geçti. |
| Python 3.14 | 16 testin tamamı geçti. |
| Python 3.12 | Aynı 16 testin tamamı geçti. |
| Codex CLI 0.147.0 | Geçici Pozitif OS kurulumunda talimat bölümü ve yedi beceri model bağlamında görüldü. Altı ajan ve örnek ayar yüklenirken tanım hatası alınmadı. Kasıtlı bozulan altı geçici ajan kopyasının her biri CLI tarafından bildirildi. |

## Testlerin kapsamı

`./scripts/validate.sh` ile önizleme, ilk kurulum, değişikliksiz eşitleme, önceki sürümden yükseltme, yedi profil arasında geçiş, yedekleme, yerel düzenlemeleri koruma ve yazma hatasından geri dönüş sınandı. Çakışan adlar, devre dışı özellikler, sembolik bağlantılar, bozuk üstveri, etkin talimat değişikliği ve sürüm düşürme girişimleri de kontrol edildi.

`python3 tests/codex_smoke.py` izole bir Codex ana dizini kullanır. Test CLI'ın deneysel hata ayıklama ve uygulama sunucusu komutlarına bağlıdır. Model görevi başlatmaz. Kullanıcının güven veya bağlantı ayarlarını değiştirmez.

## Açık doğrulamalar

- Docker servisi çalışmadığı için Linux üzerinde yerel test yürütülmedi. GitHub Actions dosyası macOS ve Linux için Python 3.11 ve 3.14 çalıştırmalarını tanımlıyor. Uzak CI çalıştırılmadı.
- [Yedi görev senaryosu](../evals/README.md) henüz modellerle karşılaştırmalı olarak yürütülmedi. Kalite, hız veya maliyet kazanımı ölçülmedi.
- Gerçek proje depoları incelenmedi veya değiştirilmedi. Profillerin yerel kurallara uyumu ilk pilotta doğrulanmalı.
