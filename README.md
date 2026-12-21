# Robot Simülasyonu

Amaç terminalde çalışan, tek dosyalık (`robot.py`) basit bir robot simülasyonu hazırlamaktır. Robot, 10×10'luk bir ızgarada engellerden geçemeyecek şekilde bir yükü alma noktasından (P) bırakma noktasına (D) taşır. Bonus olarak `OTO` komutuyla robot, BFS algoritması aracılığıyla bu işi kendi başına en kısa yoldan yapması amaçlanıyor.

## Dosyalar

|Dosya:|Açıklaması:|
|-|-|
|`robot.py`|Programın kendisi|
|`log.txt`|Örnek bir çalıştırmanın kaydı|
|`README.md`|Bu dosya|
|Ekran kaydı|<!-- BURAYA LİNKİ YAZ veya dosya adını yaz (örn. ekran-kaydi.mp4) -->|

## Nasıl çalıştırılır

1. Bilgisayarda Python 3 kurulu olmalı 
2. Terminalde `robot.py`'nin bulunduğu klasöre girip şu komut çalıştırılmalı:

```
   python robot.py
   ```

3. Geçerli Komutlar aşağıda listelenmiştir. (küçük/büyük harf fark etmez):

|Komut:|Görevi:|
|-|-|
|`W` `A` `S` `D`|Yukarı / sola / aşağı / sağa 1 hücre|
|`AL`|Robot P'nin üstündeyken yükü alır|
|`BIRAK`|Robot D'nin üstündeyken yükü bırakır|
|`OTO`|Robot kendisi en kısa yoldan P'ye, sonra D'ye gider|
|`Q`|Programdan çıkış yapar|

Haritada: `R` robot, `#` engel, `P` alma noktası, `D` bırakma noktası, `.`ise boş hücreyi temsil etmektedir.



Robotun durumu haritanın altında belirtilir: `BEKLEME`, `YÜKSÜZ HAREKET`, `YÜKLÜ HAREKET`, `GÖREV TAMAMLANDI`. Görev bittiğinde toplam adım sayısı yazılır.

Her komut ve her durum değişikliği zaman damgasıyla `log.txt` dosyasına eklenir. 

Örnek satır:

```
\[14:32:05] Komut: D -> Konum (0, 1)
```

## Kodun hangi kısmı ne yapıyor

* **Ayarlar (en üst):** harita boyutu, engel listesi (`ENGELLER`, 8 engel), log dosyasının adı, yön tablosu (`YONLER`), robotun durumunu tutan değişkenler.
* **`log\_yaz`:** `log.txt` dosyasına `\[SS:DD:SS] mesaj` satırı ekler. Dosya ekleme modunda (`"a"`) açıldığı için eski kayıtlar silinmez.
* **`durum\_degistir`:** Robotun durumunu değiştirir ve bunu log'a yazar. Durum sadece bu fonksiyon üzerinden değiştiği için hiçbir durum değişikliği log'dan kaçmaz.
* **`gecerli\_mi`:** Bir hücre haritanın içinde ve engel değilse `True` döndürür. Kısaca hedef hücrenin robotun gidip gidemeyeceği bir yer olduğunu belirtir. (BFS'te kullanılır).
* **`en\_kisa\_yol` (BFS):** Kuyruk kullanarak iki nokta arasındaki en kısa yolun bulunmasını sağlar.
* **`rastgele\_noktalar`:** Boş hücrelerden iki farklı hücre seçer (P ve D). Bu hücreler rastgele seçilmiştir. Seçerken BFS ile bu noktalara ulaşılabildiğini doğrulanır.
* **`haritayi\_yazdir`:** Haritayı ve altındaki durum satırınının (durum, adım sayısı, konum) yazılmasını sağlar.
* **`konuma\_git`:** Robotu taşır, adım sayacını artırır, log yazar, eğer hareket ilk hareketse durumu beklemeden yüksüz harekete değiştirir. Hem elle sürüş hem OTO bunu kullanır.
* **`hareket\_et`:** W/A/S/D komutunu işler. Önce yeni konumu hesaplar, sonra harita dışı ya da engel olup olmadığını kontrol eder, sorun yok ise `konuma\_git` fonksiyonunu çağırır.
* **`al` / `birak`:** Doğru yerde ve doğru durumda olup olmadığını kontrol eder. Değilse uyarı verir ve log'a yazar.
* **`yolu\_yuru` / `oto`:** BFS'in bulduğu yolda robotu adım adım yürütür, P'de yükü alınmasını, D'de bırakılmasını sağlar.
* &#x20;**Ana döngü:** Komutu okur, ilgili fonksiyonu çağırır, haritayı yazdırır ve görev bittiğinde toplam adım sayısını gösterir.

## Teknik kararlarım

* `hareket\_et` içinde robotu hemen taşımak yerine önce yeni konumu hesaplattım. Çünkü bunu yapmadan önce program, yeni konumu uygun değilse bile robotu taşımaya çalışıyordu. Artık harita dışı ya da engelse robot yerinden oynamıyor.
* Robotu harekete geçirmeyen komutlarda adım sayacını arttırmamayı tercih ettim. Reddedilen denemeler yine de log dosyasına kaydediliyor.
* Durumu `durum\_degistir` fonksiyonu ile değiştiriyorum, bu sayede log yazmayı unutulmuyor.
* P ve D'nin yerlerini seçerken hücrelerin uygunluğunu önceden kontrol ettim. Bunu yapmadığımda engeller robotun P ve D noktalarına erişimini engelleyebiliyordu.
* Hareket kodunu ortak (`konuma\\\_git`) fonksiyonunda topladım çünkü elle komut verme ve OTO aynı işi yapıyordu.

## Nerede takıldım, nasıl çözdüm

* P ve D haritada görünmüyordu. Sebebi, terminalde eski programın hâlâ açık olması ve dosyayı kaydetmemiş olmasıymış. Programı `Q` ile kapatıp dosyayı kaydettikten sonra yeniden çalıştırınca düzeldi.
* Koda yeni bir satır eklerken Enter'a basmayı unutunca iki satır birbirine yapıştı ve program hiç çalışmadı (`SyntaxError`). Terminaldeki hata mesajına bakarak buldum.
* `global` kelimesinin ne işe yaradığını ilk başta anlamamıştım. Fonksiyonun içinde dışarıdaki bir değişkeni değiştirecekse `global` yazılması gerektiğini, sadece okuyorsa gerekmediğini deneyip gördüm.
* BFS mantığını ilk başta anlamakta zorlandım. Kendim kağıda ızgara çizip elle takip edince oturdu.

## Ekran kaydı

<!-- Linki veya dosya adını yaz -->

## Kaynaklar

* **Claude:** Programı adım adım birlikte yazdım. Her adımda kodu elle yazdım, açıklamalarını okuyup anlamaya çalıştım, anlamadığım hataları sorarak ilerledim. BFS algoritmasının mantığını da buradan öğrendim.
* 

