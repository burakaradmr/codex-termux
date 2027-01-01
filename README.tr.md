# Codex Termux

[English](README.md) · **Türkçe**

Android’de Codex CLI ile çalışırken son yanıtı panoya kopyalayın, konuşarak bir taslak hazırlayın veya oturuma başka bir cihazdan bağlanın. Kurulumdan sonra Termux’ta yalnızca `codex` yazmanız yeterli.

**Test edilen ortam** · Android ARM64 · Termux · Codex CLI 0.174.0

Bağımsız bir topluluk projesidir. OpenAI veya Termux tarafından yayımlanmamıştır.

## Dil seçimi

Başlatıcı, güncelleme menüsü ve kısayol bildirimleri Türkçe cihazlarda Türkçe, diğer dillerde İngilizce görünür. Dil önceliği sırasıyla `CODEX_TERMUX_LANG`, `LC_ALL`, `LC_MESSAGES`, Android sistem dili ve `LANG` şeklindedir. Bu ayar Codex’in kendi arayüzünü veya yanıt dilini değiştirmez.

```sh
CODEX_TERMUX_LANG=en codex
CODEX_TERMUX_LANG=tr codex
```

Kalıcı seçim için `~/.bashrc` dosyanıza `export CODEX_TERMUX_LANG=tr` veya `export CODEX_TERMUX_LANG=en` ekleyin.

## Komutlar

| Komut | Termux’ta ne yapar? |
| --- | --- |
| `/rc` | Codex’in kendi uzaktan erişim menüsünü açar. |
| `/copy` | Son asistan yanıtının Markdown metnini Android panosuna kopyalar. |
| `/export clipboard` | Açık konuşmanın tamamını, kullanıcı mesajları ve işlem çıktıları dahil, panoya kopyalar. |
| `/voice` | Android konuşma tanımayı açar. Metni yazı alanına ekler. Göndermeden önce düzenleyebilirsiniz. |
| `/termux` | Kısayolları ekranın üst satırında gösterir. |

## Termux:API gerekli mi?

**Yalnızca `/copy`, `/export clipboard` ve `/voice` için gerekli.** Temel Codex kullanımı ve `/rc` için Termux:API gerekmez.

Pano ve dikte için iki bileşen gerekir. **İkisi de yüklüyse tekrar kurmanıza gerek yok.**

1. Telefona [Termux:API Android uygulamasını](https://github.com/termux/termux-api) Termux ile aynı dağıtım kaynağından kurun. Örneğin Termux’u F-Droid’den indirdiyseniz [Termux:API’yi de F-Droid’den](https://f-droid.org/packages/com.termux.api/) indirin.
2. Termux içinde `pkg install termux-api` çalıştırın. Bu paket komut satırı araçlarını kurar. Android uygulaması ayrıca yüklenir.

Kurulumu kontrol etmek için Termux’ta şu komutları çalıştırın.

```sh
/system/bin/pm path com.termux.api
command -v termux-clipboard-set termux-speech-to-text
```

İlk komutun bir APK yolu, ikincisinin iki komut yolu göstermesi beklenir. Android paket görünürlüğünü kısıtlıyorsa uygulamayı Ayarlar → Uygulamalar bölümünden de kontrol edin. Bu kontroller mikrofon iznini sınamaz. Dikte için mikrofon izni verin. Sesin nasıl işlendiği seçtiğiniz Android konuşma tanıma hizmetine bağlıdır.

## Kurulum

Standart Termux dizinlerini ve Termux paket yöneticisiyle kurulmuş Codex’i kullanır. Root gerekmez. Önce açık Codex oturumlarındaki işlerinizi kaydedip oturumları kapatın.

```sh
pkg install git clang python codex
git clone https://github.com/burakaradmr/codex-termux.git
cd codex-termux
bash install.sh
```

Kurulum betiği paket yollarını değiştirdiği için çalıştırmadan önce [betiği](install.sh) ve [C kaynak kodunu](paths.c) inceleyebilirsiniz.

Önceki `codex-termux-rc` kurulumunu güncellemek için eski depo dizininde `git remote set-url origin https://github.com/burakaradmr/codex-termux.git`, `git pull --ff-only` ve `bash install.sh` komutlarını sırayla çalıştırın. Yukarıdaki bağımlılıkları önce yükleyin. Paket yönlendirmesinin bozulmaması için iç dizin adı korunur.

## Güncelleme

Termux’ta doğrudan `codex` yazdığınızda başlatıcı **20 saatte bir** Termux paket listesini yeniler ve bu deponun GitHub’daki `main` dalını kontrol eder. Yeni sürüm varsa değişecek paketleri ve sürümlerini gösterir. **Yüklemek için onayınız gerekir.**

| Seçim | Sonuç |
| --- | --- |
| **Enter** veya **1** | Listelenen güncellemeleri yükler ve Codex’i açar. |
| **2** | Bu kontrolü atlar. Bir sonraki otomatik kontrolde yeniden sorar. |
| **3** | Gösterilen paket sürümünü ve Git commit’ini ayrı ayrı atlar. Yeni sürüm çıkınca yeniden sorar. |

Beklemeden kontrol etmek için Termux’ta `codex termux-update` çalıştırın. Bu komut atlanan sürümleri de gösterir ve işlem bitince terminale döner. Bir kez kontrol etmeden açmak için `CODEX_TERMUX_UPDATE=0 codex` kullanın. Betiklerde ve `codex exec` gibi alt komutlarda açılış menüsü çalışmaz.

Kontrol için internet gerekir. Bağlantı kurulamazsa mevcut paket listesi kullanılır ve Codex açılmaya devam eder. Tercihler `~/.cache/codex-termux/state.json` dosyasında tutulur. GitHub güncellemesi için klonladığınız dizini koruyun. Araç güncellemesi onaylandığında temiz bir `main` dalında yalnızca ileri yönde güncelleme yapılır ve gösterilen commit’in `install.sh` betiği çalışır. Yerel değişiklikler varsa önce onları kaydedin. Sürüm değişiklikleri çalışan oturumlara hemen yansımayabilir.

### Codex CLI

Yeni sürüm Termux paket deposuna ulaştığında yüklenebilir. Bu tarih masaüstü sürümünün çıkışından farklı olabilir. Önce çalışmalarınızı kaydedip açık Codex oturumlarından çıkın.

```sh
pkg update
apt-cache policy codex
apt install --only-upgrade codex
codex --version
```

`Installed` kurulu sürümü, `Candidate` yüklenebilecek sürümü gösterir. İkisi aynıysa paket deposunda daha yeni sürüm yoktur. Çalışan yerel sunucu eski sürümde kaldıysa açık görevleri kaydettikten sonra `codex app-server daemon restart` çalıştırın. Bu işlem bağlı oturumları kesebilir.

Başlatıcı, paket güncellemelerinde korunması için `dpkg-divert` kullanır. Yeni sürümde `/rc` ve pano kısayollarını tekrar kontrol edin. Codex’in soket yolu veya dışa aktarma biçimi değişirse uyumluluk güncellemesi gerekebilir.

### Codex Termux araçları

Depoyu klonladığınız dizinde çalıştırın.

```sh
git pull --ff-only
bash install.sh
```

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
