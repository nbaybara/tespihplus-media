# Kur'an metni düzeltmeleri

Tespih+ 3.6.0 ve sonrası açılışta `quran-fixes.json` dosyasını okur. Burada listelenen âyetler, uygulamanın içindeki metin yerine bu dosyadaki metinle gösterilir.

```json
{
  "version": 1,
  "ayahs": {
    "36:1": "يٰسٓ"
  }
}
```

- Anahtar `sure:âyet` (Yâsîn 1 = `"36:1"`), değer o âyetin tam Arapça metni (âyet numarası olmadan).
- Düzeltmeyi geri almak için satırı sil. Satırlar arasında virgül olmalı, sonuncusundan sonra olmamalı.
- Olmayan sure/âyet, boş ya da Arapça harf içermeyen metin atlanır. JSON bozuksa dosya yok sayılır, uygulama son kopyayla devam eder.
- Değişiklik bir sonraki açılışta görünür (GitHub dosyayı birkaç dakika önbellekte tutabilir).

Ayrıntı: ruhaniy deposunda `docs/remote-content.md`.
