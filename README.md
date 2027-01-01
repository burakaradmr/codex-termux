# Codex Termux

Android’de Codex CLI ile çalışırken son yanıtı panoya kopyalayın, konuşarak bir taslak hazırlayın veya oturuma başka bir cihazdan bağlanın. Kurulumdan sonra Termux’ta yalnızca `codex` yazmanız yeterli.

**Test edilen ortam** · Android ARM64 · Termux · Codex CLI 0.174.0

Bağımsız bir topluluk projesidir. OpenAI veya Termux tarafından yayımlanmamıştır.

## Komutlar

| Komut | Termux’ta ne yapar? |
| --- | --- |
| `/rc` | Codex’in kendi uzaktan erişim menüsünü açar. |
| `/copy` | Son asistan yanıtının Markdown metnini Android panosuna kopyalar. |
| `/export clipboard` | Açık konuşmanın tamamını, kullanıcı mesajları ve işlem çıktıları dahil, panoya kopyalar. |
| `/voice` | Android konuşma tanımayı açar. Metni yazı alanına ekler. Göndermeden önce düzenleyebilirsiniz. |
| `/termux` | Kısayolları ekranın üst satırında gösterir. |

Pano ve dikte için [Termux:API Android uygulamasını](https://github.com/termux/termux-api) Termux ile aynı dağıtım kaynağından kurun. Aşağıdaki `termux-api` paketi komut satırı istemcisidir. Dikte mikrofon izni ister. Sesin nasıl işlendiği Android’de seçtiğiniz konuşma tanıma hizmetine bağlıdır.

## Kurulum

Standart Termux dizinlerini ve Termux paket yöneticisiyle kurulmuş Codex’i kullanır. Root gerekmez. Önce açık Codex oturumlarındaki işlerinizi kaydedip oturumları kapatın.

```sh
pkg install git clang python codex termux-api
git clone https://github.com/burakaradmr/codex-termux.git
cd codex-termux
bash install.sh
```

Kurulum betiği paket yollarını değiştirdiği için çalıştırmadan önce [betiği](install.sh) ve [C kaynak kodunu](paths.c) inceleyebilirsiniz.

Önceki `codex-termux-rc` kurulumunu güncellemek için eski depo dizininde `git remote set-url origin https://github.com/burakaradmr/codex-termux.git`, `git pull --ff-only` ve `bash install.sh` komutlarını sırayla çalıştırın. Yukarıdaki bağımlılıkları önce yükleyin. Paket yönlendirmesinin bozulmaması için iç dizin adı korunur.

## Kısayollar nasıl kullanılır?

Boş sohbet satırında komutu yazıp Enter’a basın. Ek kısayollar Codex’in otomatik tamamlama listesinde görünmez. Yapıştırılmış bloklar yorumlanmaz. Kısayollar `codex`, `codex resume`, `codex fork` ve `codex --no-alt-screen` ile etkileşimli kullanımda devrededir. Yalnızca yerleşik komutları kullanmak için `CODEX_TERMUX_KEYS=0 codex` çalıştırın.

**Pano gizliliği** · Kopyalama, Codex’in `/export` komutunu kullanır. Geçici Markdown dosyası özel `~/.rcd` dizininde oluşturulur ve işlem sonunda silinir. İşlem zorla sonlandırılırsa dosya kalabilir. Görev sürerken dışa aktarım kullanılamaz. Son yanıt Markdown bölüm başlıklarından ayrıştırılır. Yanıttaki aynı adlı başlıklar sonucu etkileyebilir. Panoya hassas bilgi kopyalamadan önce içeriği kontrol edin.

**Uyumluluk** · 0.174.0 sürümünde `/daemon`, `/config`, `/model`, `/permissions`, `/theme`, `/usage` ve `/worktree` menülerinin açıldığı doğrulandı. Bunlar yerleşik Codex komutlarıdır. `/ide` etkin bir VS Code veya Cursor eklentisine ihtiyaç duyar. Masaüstüne geçiş sağlayan `/app` Android’de yoktur. `/voice` tek seferlik dikte sunar. Canlı sesli görüşme ve yanıtın bir bölümünü seçerek kopyalama desteklenmez.

## Uzaktan erişim

1. Termux’ta `codex` yazın. Gerekirse ChatGPT hesabınızla oturum açın.
2. Codex içinde `/rc` yazıp **Enable** seçeneğini seçin.
3. Bir cihaz bağlamak için **Add device** seçeneğini kullanın. Eşleştirme kodunu paylaşmayın.
4. Erişimi kapatmak için aynı menüden **Disable** seçeneğini seçin.

Kurulum uzaktan erişimi kendiliğinden açmaz. Android arka plan işlemlerini durdurursa bağlantı kesilebilir.

## Nasıl çalışır?

Codex, yerel sunucunun soketi için Android’de yazma izni bulunmayabilen `/tmp/codex-daemon-<UID>` dizinini kullanır. Yalnızca soketi taşımak yeterli olmaz. Codex, menüyü açarken bağlantı hedefini de denetler.

- [Başlatıcı](launcher), Codex ve ondan başlatılan işlemler için küçük bir paylaşımlı kitaplığı `LD_PRELOAD` ile yükler. Kitaplık ilgili soket dizinini `~/.rcd` altına yönlendirir ve bağlantı okunurken Codex’in beklediği yolu döndürür. Dizin izinleri `0700` olarak ayarlanır.
- `dpkg-divert`, paketle gelen programı `$PREFIX/libexec/codex-termux-rc/codex` altında tutar. Başlatıcı normal `codex` komutunu devralır. Kabuk ayarlarını düzenlemek gerekmez.
- Kurulum, `~/.codex/packages/app-server-daemon/current` bağlantısını oluşturur. Yerel sunucunun otomatik başlatılmasını açar ve Codex’in bağımsız sunucu güncellemelerini kapatır. Codex paketini Termux üzerinden güncelleyebilirsiniz.

## Testler

`python -B -m unittest -v` komutu Markdown ayrıştırmayı, geçici dosya temizliğini ve diktenin otomatik gönderilmemesini sınar. Testlerde Android API çağrıları taklit edilir.

## Sorun giderme

**Enable pasif görünüyorsa** açık oturumdan `/exit` ile çıkın. Termux’ta aşağıdaki kontrolleri çalıştırın.

```sh
type -a codex
codex --version
codex app-server daemon version
```

Eski bir kabuk işlevi veya takma ad görünüyorsa onu kaldırıp yeni bir terminal açın. Sunucu çalışmıyorsa `codex app-server daemon start` komutunu deneyin. Yeni Codex sürümlerinde soket yolları değişebilir. Sorun bildirirken sürümü ve hata metnini ekleyin. Oturum bilgilerini veya eşleştirme kodlarını yayımlamayın.

## Kaldırma

Önce uzaktan erişimi kapatın ve açık işlerinizi kaydedin. Depo dizininde çalıştırın.

```sh
bash uninstall.sh
```

Betik yerel sunucuyu durdurur, paket programını eski yoluna taşır ve sunucu ayarlarını varsayılan değerlere döndürür (`daemon_auto_start=false`, `daemon_updates=true`). Daha önce özel değerler kullandıysanız yeniden ayarlayın. Sohbetler, hesap bilgileri ve `~/.rcd` dizini korunur.
