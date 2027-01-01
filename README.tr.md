<p align="right"><a href="README.md">English</a> · <b>Türkçe</b></p>

<p align="center"><img src="docs/cover.svg" width="100%" alt="Codex Termux"/></p>

<p align="center">
  <a href="https://github.com/burakaradmr/codex-termux/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/burakaradmr/codex-termux?style=flat-square&amp;labelColor=102327&amp;color=87fcbc"/></a>
  <img alt="Android ARM64" src="https://img.shields.io/badge/Android-ARM64-87fcbc?style=flat-square&amp;labelColor=102327"/>
  <img alt="Codex CLI 0.174.0" src="https://img.shields.io/badge/Codex_CLI-0.174.0-ffc676?style=flat-square&amp;labelColor=102327"/>
  <a href="#language"><img alt="English and Turkish" src="https://img.shields.io/badge/EN-TR-87fcbc?style=flat-square&amp;labelColor=102327"/></a>
</p>

<p align="center">
  <b>Android telefonunda Codex CLI kullan.</b><br/>
  İsteğini sesle yaz, Termux’ta düzenle, yanıtı istediğin Android uygulamasına yapıştır.
</p>

<p align="center"><a href="#install">Kurulum</a> · <a href="#first">İlk oturum</a> · <a href="#commands">Komutlar</a> · <a href="#api">Termux:API</a> · <a href="#updates">Güncelleme</a> · <a href="#help">Yardım</a></p>

<a id="install"></a>

## Kurulum

Standart Termux kurulumu yeterli. Root gerekmez. Başlamadan önce çalışmalarını kaydet ve açık Codex oturumlarını kapat.

```sh
pkg install git clang python codex
git clone https://github.com/burakaradmr/codex-termux.git
cd codex-termux
bash install.sh
codex
```

[Kurulum betiği](install.sh) çalıştırılabilir dosyanın yolunu değiştirir. Güncelleme ve kaldırma için depo klasörünü sakla. **Uzaktan erişim için Termux:API gerekmez.** Pano ve dikte için [iki API bileşenini de kur](#api).

<a id="first"></a>

## İlk oturum

Gerekirse oturum aç. Bildiğin bir proje klasöründe şunu dene.

1. `/voice` yaz ve “Bu projeyi anlamak için önce hangi dosyayı açmalıyım?” diye sor.
2. Ekrandaki metni kontrol et. İstersen düzenle, sonra Enter’a bas.
3. Yanıt tamamlanınca `/copy` yaz. Artık yanıtı notlarına yapıştırabilirsin.

**Başka bir cihaz bağlamak ister misin?** `/rc` yaz, **Enable** ve ardından **Add device** seçeneklerini kullan. Eşleştirme kodunu gizli tut. Erişimi kapatmak için **Disable** seçeneğini kullan. Android arka plan işlemini durdurursa bağlantı kesilebilir.

<a id="commands"></a>

## Komutlar

| Komut | Termux’ta ne yapar? |
| --- | --- |
| `/rc` | Codex’in kendi uzaktan erişim menüsünü açar. |
| `/copy` | Son asistan yanıtının Markdown metnini Android panosuna kopyalar. |
| `/export clipboard` | Açık konuşmanın tamamını, kullanıcı mesajları ve işlem çıktıları dahil, panoya kopyalar. |
| `/voice` | Android konuşma tanımayı açar. Metni yazı alanına ekler. Göndermeden önce düzenleyebilirsin. |
| `/termux` | Kısayolları ekranın üst satırında gösterir. |

Boş sohbet satırında komutu yazıp Enter’a bas. Ek kısayollar Codex’in otomatik tamamlama listesinde görünmez. Yapıştırılmış bloklar yorumlanmaz. Kısayollar `codex`, `codex resume`, `codex fork` ve `codex --no-alt-screen` ile etkileşimli kullanımda devrededir. Yalnızca yerleşik komutları kullanmak için `CODEX_TERMUX_KEYS=0 codex` çalıştır.

<a id="api"></a>

## Termux:API

**Yalnızca `/copy`, `/export clipboard` ve `/voice` için gerekli.** Temel Codex kullanımı ve `/rc` için Termux:API gerekmez.

Pano ve dikte için iki bileşen gerekir. **İkisi de yüklüyse tekrar kurmana gerek yok.**

1. Telefona [Termux:API Android uygulamasını](https://github.com/termux/termux-api) Termux ile aynı dağıtım kaynağından kur. Örneğin Termux’u F-Droid’den indirdiysen [Termux:API’yi de F-Droid’den](https://f-droid.org/packages/com.termux.api/) indir.
2. Termux içinde `pkg install termux-api` çalıştır. Bu paket komut satırı araçlarını kurar. Android uygulaması ayrıca yüklenir.

Kurulumu kontrol etmek için Termux’ta şu komutları çalıştır.

```sh
/system/bin/pm path com.termux.api
command -v termux-clipboard-set termux-speech-to-text
```

İlk komutun bir APK yolu, ikincisinin iki komut yolu göstermesi beklenir. Android paket görünürlüğünü kısıtlıyorsa uygulamayı Ayarlar → Uygulamalar bölümünden de kontrol et. Bu kontroller mikrofon iznini sınamaz. Dikte için mikrofon izni ver. Sesin nasıl işlendiği seçtiğin Android konuşma tanıma hizmetine bağlıdır.

<details>
<summary><b>Panoya ne kopyalanır?</b></summary>

Kopyalama, Codex’in `/export` komutunu kullanır. Geçici Markdown dosyası özel `~/.rcd` dizininde oluşturulur ve işlem sonunda silinir. İşlem zorla sonlandırılırsa dosya kalabilir. Görev sürerken dışa aktarım kullanılamaz. Son yanıt Markdown bölüm başlıklarından ayrıştırılır. Yanıttaki aynı adlı başlıklar sonucu etkileyebilir. Panoya hassas bilgi kopyalamadan önce içeriği kontrol et.

</details>

<a id="updates"></a>

## Güncelleme

Termux’ta doğrudan `codex` yazdığında başlatıcı **20 saatte bir** Termux paket listesini yeniler ve bu deponun GitHub’daki `main` dalını kontrol eder. Yeni sürüm varsa değişecek paketleri ve sürümlerini gösterir. **Yüklemek için onayın gerekir.**

| Seçim | Sonuç |
| --- | --- |
| **Enter** veya **1** | Listelenen güncellemeleri yükler ve Codex’i açar. |
| **2** | Bu kontrolü atlar. Bir sonraki otomatik kontrolde yeniden sorar. |
| **3** | Gösterilen paket sürümünü ve Git commit’ini ayrı ayrı atlar. Yeni sürüm çıkınca yeniden sorar. |

Beklemeden kontrol etmek için Termux’ta `codex termux-update` çalıştır. Bu komut atlanan sürümleri de gösterir ve işlem bitince terminale döner. Bir kez kontrol etmeden açmak için `CODEX_TERMUX_UPDATE=0 codex` kullan. Betiklerde ve `codex exec` gibi alt komutlarda açılış menüsü çalışmaz.

Kontrol için internet gerekir. Bağlantı kurulamazsa mevcut paket listesi kullanılır ve Codex açılmaya devam eder. Tercihler `~/.cache/codex-termux/state.json` dosyasında tutulur. GitHub güncellemesi için klonladığın dizini koru. Araç güncellemesi onaylandığında temiz bir `main` dalında yalnızca ileri yönde güncelleme yapılır ve gösterilen commit’in `install.sh` betiği çalışır. Yerel değişiklikler varsa önce onları kaydet. Sürüm değişiklikleri çalışan oturumlara hemen yansımayabilir.

<details>
<summary><b>Elle güncelleme ve eski sürümden geçiş</b></summary>

Yeni sürüm Termux paket deposuna ulaştığında yüklenebilir. Bu tarih masaüstü sürümünün çıkışından farklı olabilir. Önce çalışmalarını kaydedip açık Codex oturumlarından çık.

```sh
pkg update
apt-cache policy codex
apt install --only-upgrade codex
codex --version
```

**Günlük kullanımda yalnızca `codex` yaz.** Güncellemeden sonra eski sunucu hâlâ çalışıyorsa başlatıcı sürümü kontrol edip yeniden başlatmayı teklif eder. İngilizce menüde **Y**, Türkçe menüde **E** yazıp Enter’a bas. Yeniden başlatma açık görevleri kesebilir. Ertelemek için yalnızca Enter’a bas.

Başlatıcı, paket güncellemelerinde korunması için `dpkg-divert` kullanır. Yeni sürümde `/rc` ve pano kısayollarını tekrar kontrol et. Codex’in soket yolu veya dışa aktarma biçimi değişirse uyumluluk güncellemesi gerekebilir.

### Codex Termux araçları

Depoyu klonladığın dizinde çalıştır.

```sh
git pull --ff-only
bash install.sh
```

Önceki `codex-termux-rc` kurulumunu güncellemek için eski depo dizininde `git remote set-url origin https://github.com/burakaradmr/codex-termux.git`, `git pull --ff-only` ve `bash install.sh` komutlarını sırayla çalıştır. Yukarıdaki bağımlılıkları önce yükle. Paket yönlendirmesinin bozulmaması için iç dizin adı korunur.

</details>

<a id="language"></a>

## Dil seçimi

Kurulum mesajları, güncelleme menüsü ve kısayol bildirimleri tüm cihazlarda varsayılan olarak İngilizce görünür. Tek oturum için aşağıdaki komutlardan birini kullan.

```sh
CODEX_TERMUX_LANG=en codex
CODEX_TERMUX_LANG=tr codex
```

Türkçeyi kalıcı olarak seçmek için `~/.bashrc` dosyana `export CODEX_TERMUX_LANG=tr` ekle. İngilizceye dönmek için bu satırı kaldır ve `unset CODEX_TERMUX_LANG` çalıştır. Bu ayar Codex’in kendi arayüzünü veya yanıt dilini değiştirmez.

<a id="help"></a>

## Yardım

<details>
<summary><b>Enable neden pasif?</b></summary>

**Enable pasif görünüyorsa** açık oturumdan `/exit` ile çık. Termux’ta aşağıdaki kontrolleri çalıştır.

```sh
type -a codex
codex --version
codex app-server daemon version
```

Eski bir kabuk işlevi veya takma ad görünüyorsa onu kaldırıp yeni bir terminal aç. Sunucu çalışmıyorsa `codex app-server daemon start` komutunu dene. Yeni Codex sürümlerinde soket yolları değişebilir. Sorun bildirirken sürümü ve hata metnini ekle. Oturum bilgilerini veya eşleştirme kodlarını yayımlama.

</details>

<details>
<summary><b>Android’de hangi özellikler çalışıyor?</b></summary>

0.174.0 sürümünde `/daemon`, `/config`, `/model`, `/permissions`, `/theme`, `/usage` ve `/worktree` menülerinin açıldığı doğrulandı. Bunlar yerleşik Codex komutlarıdır. `/ide` etkin bir VS Code veya Cursor eklentisine ihtiyaç duyar. Masaüstüne geçiş sağlayan `/app` Android’de yoktur. `/voice` tek seferlik dikte sunar. Canlı sesli görüşme ve yanıtın bir bölümünü seçerek kopyalama desteklenmez.

</details>

<details>
<summary><b>Başlatıcı nasıl çalışıyor?</b></summary>

Codex, yerel sunucunun soketi için Android’de yazma izni bulunmayabilen `/tmp/codex-daemon-<UID>` dizinini kullanır. Yalnızca soketi taşımak yeterli olmaz. Codex, menüyü açarken bağlantı hedefini de denetler.

- [Başlatıcı](launcher), Codex ve ondan başlatılan işlemler için küçük bir paylaşımlı kitaplığı `LD_PRELOAD` ile yükler. Kitaplık ilgili soket dizinini `~/.rcd` altına yönlendirir ve bağlantı okunurken Codex’in beklediği yolu döndürür. Dizin izinleri `0700` olarak ayarlanır.
- `dpkg-divert`, paketle gelen programı `$PREFIX/libexec/codex-termux-rc/codex` altında tutar. Başlatıcı normal `codex` komutunu devralır. Kabuk ayarlarını düzenlemek gerekmez.
- Kurulum, `~/.codex/packages/app-server-daemon/current` bağlantısını oluşturur. Yerel sunucunun otomatik başlatılmasını açar ve Codex’in bağımsız sunucu güncellemelerini kapatır. Codex paketini Termux üzerinden güncelleyebilirsiniz.

</details>

<details>
<summary><b>Nasıl kaldırırım?</b></summary>

Önce uzaktan erişimi kapat ve açık işlerini kaydet. Depo dizininde çalıştır.

```sh
bash uninstall.sh
```

Betik yerel sunucuyu durdurur, paket programını eski yoluna taşır ve sunucu ayarlarını varsayılan değerlere döndürür (`daemon_auto_start=false`, `daemon_updates=true`). Daha önce özel değerler kullandıysan yeniden ayarla. Sohbetler, hesap bilgileri ve `~/.rcd` dizini korunur.

</details>

---

Android ARM64 ve Codex CLI 0.174.0 ile denendi. Testleri `python -B -m unittest -v` ile çalıştırabilirsin. Testler Android API çağrılarını taklit eder.

[@burakaradmr](https://github.com/burakaradmr) tarafından geliştirilen bağımsız bir topluluk projesi. OpenAI veya Termux ile bağlantısı yoktur.
