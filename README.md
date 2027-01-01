# Codex Termux RC

Termux’ta `codex` yazın, ardından Codex içinde `/rc` menüsünü açın. Bu küçük uyumluluk aracı, Android’de yerel sunucunun soket oluşturmasını ve Codex’in sunucuyu doğrulamasını sağlar.

**Test edilen ortam** · Android ARM64 · Termux · Codex CLI 0.174.0

Bağımsız bir topluluk projesidir. OpenAI veya Termux tarafından yayımlanmamıştır.

## Kurulum

Standart Termux dizinlerini ve Termux paket yöneticisiyle kurulmuş Codex’i kullanır. Root gerekmez. Önce açık Codex oturumlarındaki işlerinizi kaydedip oturumları kapatın.

```sh
pkg install git clang codex
git clone https://github.com/burakaradmr/codex-termux-rc.git
cd codex-termux-rc
bash install.sh
```

Kurulum betiği paket yollarını değiştirdiği için çalıştırmadan önce [betiği](install.sh) ve [C kaynak kodunu](paths.c) inceleyebilirsiniz.

## Kullanım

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
