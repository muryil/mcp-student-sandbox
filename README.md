# mystery_module

Bu depo içindeki `mystery_module.py` modülü, temel bir ikinci dereceden (quadratic) denklem çözme yardımcı fonksiyonu sağlar. Aşağıda modülün ne yaptığı, nasıl çalıştığı, kullanım örnekleri ve dikkat edilmesi gereken noktalar profesyonel bir şekilde açıklanmıştır.

## Özet

- Modül: `mystery_module.py`
- Sağlanan fonksiyon: `fn_x(a, b, c)`
- Amaç: a*x^2 + b*x + c = 0 şeklindeki ikinci dereceden denklemin köklerini hesaplamak.
- Davranış: Diskriminant (b^2 - 4ac) negatifse `None` döner (gerçek kök yok), değilse iki kökü içeren bir tuple döner.

## Fonksiyon açıklaması

### fn_x(a, b, c)

- Açıklama: Verilen katsayılarla a*x^2 + b*x + c = 0 denkleminin gerçek köklerini hesaplar.
- Girdi parametreleri:
  - `a` (number): x^2 teriminin katsayısı. `a` sıfır olmamalıdır aksi halde bu bir ikinci dereceden denklem olmaz.
  - `b` (number): x teriminin katsayısı.
  - `c` (number): sabit terim.
- Döndürür:
  - Eğer diskriminant (d = b^2 - 4ac) < 0 ise: `None` (gerçek kök yok).
  - Aksi halde: `(x1, x2)` şeklinde iki gerçek kök içeren `tuple`.

- Hatalar / kenar durumlar:
  - `a == 0` durumunda fonksiyon şu an özel bir kontrol yapmaz ve sonrasında 2*a ile bölme sırasında `ZeroDivisionError` üretir. Üretim kullanımı için çağıran tarafın `a != 0` garanti etmesi veya fonksiyona ek bir doğrulama eklenmesi önerilir.
  - Diskriminant negatif olduğu durumda fonksiyon `None` döndürür; çağıran kod `None` kontrolü yapmalıdır.

## Kullanım örnekleri

Basit kullanım örnekleri Python REPL veya script içinde:

```python
from mystery_module import fn_x

# Örnek 1: İki farklı gerçek köke sahip denklem
roots = fn_x(1, -3, 2)  # x^2 - 3x + 2 = 0
print(roots)            # çıktı: (2.0, 1.0)

# Örnek 2: Tek katlı (çakışık) kök
roots = fn_x(1, 2, 1)   # x^2 + 2x + 1 = 0
print(roots)            # çıktı: (-1.0, -1.0)

# Örnek 3: Gerçek kök yok
roots = fn_x(1, 0, 1)   # x^2 + 1 = 0
print(roots)            # çıktı: None

# Kenar durum: a == 0 (çağıran bu durumu yönetmeli)
# roots = fn_x(0, 2, 1)  # bu çağrı ZeroDivisionError veya yanlış davranışa yol açar
```

## Önerilen geliştirmeler

1. `a == 0` için açık kontrol ekleyin ve uygun bir `ValueError` fırlatın veya lineer denklem davranışını destekleyin:

```python
def fn_x(a, b, c):
    if a == 0:
        raise ValueError("'a' sıfır olamaz; bu bir ikinci dereceden denklem değildir.")
    # mevcut kod devam eder...
```

2. Karmaşık kökleri de desteklemek isterseniz, `cmath` kullanarak kompleks kökleri döndürebilirsiniz (ve `None` yerine complex çift döndürebilirsiniz).

3. Fonksiyon için kısa bir birim testi ekleyin (pytest ile):
   - Normal iki kök testi
   - Tek katlı kök testi
   - Diskriminant negatif -> `None` testi
   - `a == 0` -> `ValueError` beklenen test (eğer kontrol eklenirse)

## Fonksiyonun nasıl çalıştığı (kısa teknik açıklama)

- Diskriminant `d = b**2 - 4*a*c` hesaplanır.
- Eğer `d < 0` ise fonksiyon `None` döndürür (şu an sadece gerçek kökleri ilgilendirir).
- Aksi halde iki kök aşağıdaki formülle hesaplanır:
  - x1 = (-b + sqrt(d)) / (2*a)
  - x2 = (-b - sqrt(d)) / (2*a)
- Hesaplamada `math.sqrt` kullanıldığı için `d` negatif olduğunda ValueError yerine kod kontrol ederek `None` döndürür.

## Lisans ve katkı
Bu depo örnek amaçlıdır. Kendi projelerinizde kullanırken lisans ve güvenlik gereksinimlerinize göre uyarlayın.

