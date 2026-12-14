# Codex ile uyumluluk

14 Aralık 2026 tarihinde incelenen resmî OpenAI belgeleri ve CAF 1.0.0 kararları aşağıdadır.

| Belge | CAF kararı |
| --- | --- |
| [AGENTS.md ve öncelik sırası](https://learn.chatgpt.com/docs/agent-configuration/agents-md) | Kök dizinde etkin olan dosyaya tek bir işaretli bölüm eklenir. Dolu `AGENTS.override.md` önceliklidir. Alt dizin talimatları korunur. |
| [Alt ajanlar ve TOML şeması](https://learn.chatgpt.com/docs/agent-configuration/subagents) | Her dosyada `name`, `description`, `developer_instructions` bulunur. Model ve düşünme düzeyi sabitlenmez. İzinler ve MCP bağlantıları ana oturumdan gelir. |
| [Beceriler ve yerel keşif](https://learn.chatgpt.com/docs/build-skills) | Her beceri `.agents/skills/caf-*/SKILL.md` içinde ad ve kapsam açıklaması taşır. Türkçe görünen ad ve örnek talep `agents/openai.yaml` içindedir. |
| [Proje yapılandırması ve güven](https://learn.chatgpt.com/docs/config-file/config-basic) | Kurulum güven ayarı eklemez. Projeyi inceleyin ve yalnızca güvendiğiniz projelerde yerel yapılandırmayı etkinleştirin. |
| [Yapılandırma başvurusu](https://learn.chatgpt.com/docs/config-file/config-reference) | İsteğe bağlı eşzamanlılık örneği ayrı tutulur. Kullanıcı ayarlarına veya proje yapılandırmasına yazılmaz. |

## Uygulama sınırları

- CAF içindeki `.caf/`, profil, plan ve değerlendirme dosyalarını CAF yönetir. Talimat bloğu gerektiğinde bunlara yönlendirir. Codex'in dosya keşfiyle otomatik olarak yüklenen içeriklerden ayrıdırlar.
- CAF doğrulayıcısı kendi dar dosya biçimini denetler. Ajanlarda üç temel alanı, beceri başlıklarında sabit alan sırasını ve tek satır çift tırnaklı açıklamaları bekler. Codex başka isteğe bağlı alanlar da destekler. Yeni bir alan eklerken doğrulayıcıyı ve testini birlikte güncelleyin.
- Varsayılan talimat bütçesi 32 KiB'dir. Kurucu, tek başına kök dosya bu sınırı aşarsa uyarır. Birleşik bütçeyi, global ayarları ve alt dizindeki farklı kuralları hedef projede ayrıca kontrol edin.
- Bir ajanın salt okunur çalışmasını isteyen metin, işletim sistemi düzeyinde yazma engeli sağlamaz. Gerçek sınırlar oturum izinleri, sandbox ve onay politikalarına bağlıdır. Yayın kurallarını hedef projenin CI ve dal koruma ayarlarında da uygulayın.
- Mevcut MCP bağlantılarından yalnızca ilgili ve izinli olanları kullanın. Doküman karşılaştırması için OpenAI Docs, tarayıcı doğrulaması için mevcut tarayıcı aracı, değişiklik incelemesi için ilgili depo bağlantısı kullanılabilir. CAF yeni bağlantı kurmaz veya kimlik bilgisi taşımaz.
