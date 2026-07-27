# Simple port scanner

Bu oddiy banner grabber tool. To'liq emas, o'zim ham o'rganish bosqichidaman va o'rganganlarimni ushbu loyihaga qo'llab kelaman.

O'rganish uchun "Black Hat Python" kitobi 2-nashrini tavsiya qilaman.

## Disclaimer
Bilaman, tool hali juda zaif ammo shunday bo'lsa ham o'zingizga tegishli bo'lmagan qurilmaga nisbatan ishlatmang.

## O'rnatish

Qo'shimcha kutubxonalar talab etilmaydi, shundoq clone qilasiz va ishlataverasiz, standart kutubxonalardan foydalanilgan.

```bash
git clone https://github.com/orifjondev/simple_scanner.git	
cd simple_scanner
```

## Ishlatish
 
Bitta yoki bir nechta portni tekshirish:
```bash
python3 banner_grabber.py -t 127.0.0.1 -p 22,80,3306
```
 
Portlar ko'rsatilmasa — barcha portlar (1-65535) tekshiriladi:
```bash
python3 banner_grabber.py -t 127.0.0.1
```
### Argumentlar
 
| Flag | Tavsif | Majburiymi |
|------|--------|------------|
| `-t`, `--target` | Nishon IP manzili yoki host nomi | Ha |
| `-p`, `--port` | Tekshiriladigan portlar, vergul bilan ajratilgan (masalan `22,80,3306`) | Yo'q — berilmasa, barcha portlar tekshiriladi |

## Litsenziya
 
MIT



