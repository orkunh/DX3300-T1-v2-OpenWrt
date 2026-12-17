# DX3300-T1 v2 Hybrid Firmware

Matrix V17 tabanlı, Zyxel DX3300-T1 v2 için bağımsız hibrit firmware geliştirme projesi.

## Mimari

- Matrix V17 içindeki OEM kernel ve donanım sürücüleri korunur.
- RootFS, Matrix SquashFS araçları ile LZMA ve 256 KiB blok boyutunda yeniden oluşturulur.
- Klasik LuCI, çift bantlı extender profil/tarama/bağlantı altyapısı ve DHCP teşhisi RootFS içinde bulunur.
- Eski mesh başlangıcı yalnızca etkinleştirildiğinde çalışacak şekilde düzenlenmiştir.
- Hedef, mevcut firmware yerine tek parça BIN yüklemektir; ek paket kurulumu hedeflenmez.

## Ana derleme

[Hybrid build](https://github.com/orkunh/DX3300-T1-v2-OpenWrt/actions/workflows/build-hybrid.yml)

Referans: [Matrix V17](https://github.com/majad00/Openwrt_Zyxel-EX3301-T0/tree/d4e41e2941f1981d6950e27664103b6353b82d51), sabit commit ve SHA256 doğrulaması. V0.13 geliştirmeleri temel alınmıştır. Önceki workflow dosyaları geçmiş ve karşılaştırma için korunmuştur.

## Durum

Host üzerinde kernel bütünlüğü, LZMA RootFS, dosya metadata ve örnek yazılım testleri doğrulanmıştır. Gerçek cihazda açılış, radyo eşlemesi, DHCP/NAT etkinleştirme ve yeniden bağlanma henüz doğrulanmamıştır. Otomatik yeniden bağlanma tamamlanmamıştır.

## Sürüm kriterleri

Yayınlanabilir BIN için desteklenen firmware konteyneri ve geçerli yetkilendirme/imza doğrulaması, cihaz uyumluluğu ve kurtarma yöntemi gereklidir. Mevcut artifact yalnızca derleme bileşenleri ve doğrulama raporlarıdır. Modeme yüklenmemelidir. Derleme başarısı, cihazda çalıştığı anlamına gelmez.

Matrix kaynak kodu ve orijinal lisans bildirimleri korunur; OEM bileşenleri kendi lisanslarına tabidir.
