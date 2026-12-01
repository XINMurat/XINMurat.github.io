---
layout: evidence
title: "İspat metinleri: `OneSidedBound.lean` (P5, P8, P9)"
lang: tr
---

# İspat metinleri: `OneSidedBound.lean` (P5, P8, P9)

Kaynak: `grh-lean/grh/src/New/Reduction/OneSidedBound.lean`. Satır numaraları bu dosyaya aittir.
Gösterim: $R_q(y)$ = `primeRemainder d q y`; $q_0$ = `P.q₀`; $\varphi$ = totient; $L=\log b$ = `D.logB`;
$A=\#\Phi_a$ = `#D.aPlaces`; $B=\#\Phi_b$ = `#D.bPlaces`; $T$ = `D.totalRemainder`; $f$ = `D.f`; $a$ = `D.a`; $m$ = `D.m`.

Etiketler: **[kaynak]** = ara iddia kaynakta açıkça yazılı (have tipi, calc satırı); **[tahmin]** = otomatik taktiğin çözdüğü ara hedef kaynakta yazmıyor, benim yeniden kurduğum iddia.

Atıf yapılan lemmaların önermeleri (yalnız önermeler okundu):
- `star_inequality` (MainInequality.lean:87): $m\,T \le f\,a\,L^5$.
- `totalRemainder_eq` (PrimeSums.lean:177): $T = a\,\big(B\,(R_{q_0}(x)-R_{q_0}(x_1)) + A\,R_1(x_1)\big)$.
- `f_eq_card_aPlaces_mul` (PrimeSums.lean:83): $f = A\,\varphi(q_0)$.
- `card_aPlaces` (PrimeSums.lean:79): $A = \mathrm{towerDeg}(\text{towerExp})$.
- `abs_primeRemainder_sub_le` (PrimeNumberTheorem.lean:116): $1\le y\le z \Rightarrow |R_q(z)-R_q(y)| \le 13\,(z-y)/y$.

---

## P5 — Önerme S5 (`Data.primeRemainder_le`, :33-67)

**İddia.** $R_{q_0}(x) \le \varphi(q_0)L^6/m + |R_{q_0}(x_1)| + L\,|R_1(x_1)|$.

**Fikir.** Toplam kalan $T$'nin özdeşliği $R_{q_0}(x)$'i $T/(aB)$, $R_{q_0}(x_1)$ ve $(A/B)R_1(x_1)$ cinsinden yazmaya izin verir. Ana eşitsizlik $mT\le f a L^5$ ilk terimi sınırlar; $f=A\varphi(q_0)$ yerine konunca $a$ sadeleşir ve $\varphi(q_0)(A/B)L^5/m$ kalır. Son olarak $A\le BL$ yani $A/B\le L$ hem bu terimde hem $R_1(x_1)$ teriminin katsayısında kullanılır; kalan terimler mutlak değerle üstten sınırlanır.

1. $0<m$ [kaynak] `:38` (`HasLogBound.pos`).
2. $0<a$ [kaynak] `:39`.
3. $0<L$ [kaynak] `:40`.
4. $0<A$ [kaynak] `:41-43`: $A=\mathrm{towerDeg}$ yeniden yazılır, pozitifliği `HasLogBound.pos`'tan.
5. $A\le B\,L$ [kaynak] `:44-46`: `card_aPlaces` ile yeniden yazılıp `towerDeg_le_card_bPlaces_mul` uygulanır.
6. $0<B$ [kaynak] `:47-48`: $0<A\le BL$ ve $L>0$ ise $BL>0$, dolayısıyla $B>0$.
7. $A/B\le L$ [kaynak] `:49`: 5. adımı $B>0$ ile bölerek.
8. $T\le f\,a\,L^5/m$ [kaynak] `:50-51`: `star_inequality`'yi $m>0$ ile bölerek.
9. $R_{q_0}(x) = \dfrac{T}{aB} + R_{q_0}(x_1) - \dfrac{A}{B}R_1(x_1)$ [kaynak] `:52-56`: `totalRemainder_eq` yerine konur, `field` ($a,B\ne0$ kullanarak) cebirsel özdeşliği kapatır.
10. $\le \dfrac{f a L^5/m}{aB} + |R_{q_0}(x_1)| + \dfrac{A}{B}|R_1(x_1)|$ [kaynak] `:57-60`. `grw` alt adımları [tahmin]: (i) 8. adım ile $T$ büyütülür ($1/(aB)\ge0$); (ii) $R_{q_0}(x_1)\le|R_{q_0}(x_1)|$; (iii) $-\frac AB R_1 = \frac AB(-R_1)$ ve $-R_1\le|R_1|$ (katsayı $A/B\ge0$).
11. $= \dfrac{\varphi(q_0)\,(A/B)\,L^5}{m} + |R_{q_0}(x_1)| + \dfrac{A}{B}|R_1(x_1)|$ [kaynak] `:61-65`: $f=A\varphi(q_0)$ yerine konur, `field` ile $a$ sadeleşir.
12. $\le \dfrac{\varphi(q_0)L^6}{m} + |R_{q_0}(x_1)| + L|R_1(x_1)|$ [kaynak] `:66-67`. `grw` alt adımları [tahmin]: iki yerde $A/B\le L$ (7. adım) uygulanır, sonra $L\cdot L^5 = L^6$ (`pow_succ'`); monotonluk yan koşulları ($L^5\ge0$, $\varphi\ge0$, $m>0$, $|R_1|\ge0$) otomatik.

**Açıklayamadığım iç adımlar (P5):** 10. ve 12. adımda `grw`'in hangi yan koşulları (pozitiflik) nasıl kapattığı; 9. ve 11. adımdaki `field` taktiğinin iç normalizasyonu (özdeşlik doğru, ama ara biçimler görünmüyor); `star_inequality` ve `towerDeg_le_card_bPlaces_mul`'un kendi ispatları (kapsam dışı).

---

## P8 — Önerme S8 (`eventually_primeRemainder_natCast_le`, :125-155)

**İddia.** $0<\varepsilon<1/100$ ise yeterince büyük her tamsayı $x$ için $R_{q_0}(x) \le (64\varphi(q_0)+3)\,x^{-1/2+6\varepsilon}$.

**Fikir.** Büyük $x$ için, $D.x=x$, $L\le 2x^\varepsilon$, $m\ge x^{1/2}$, $\log x_1\ge x^{\varepsilon/12}$ olan veri $D$ seçilir; asal sayı teoremi $|R_{q_0}(x_1)|,|R_1(x_1)|\le x^{-2}$ verir. Bunlar S5'e konur: ilk terim $\varphi(q_0)\,2^6x^{6\varepsilon}/x^{1/2}$, diğerleri $x^{-2}$ ve $2x^\varepsilon x^{-2}$ olur; her biri $x^{-1/2+6\varepsilon}$'nin katıdır, katsayılar toplamı $64\varphi(q_0)+1+2$.

1. Filtre: büyük $x$ için $D$ (S `eventually_exists_data_scales`), $x_1$ ölçeğinde kalan sınırı (`eventually_abs_primeRemainder_exp_le`) ve $x\ge1$ birlikte geçerli [kaynak] `:131-133`.
2. $1\le x$ (reel) [kaynak] `:134`.
3. $0<x$ [kaynak] `:135`.
4. $|R_{q_0}(x_1)|\le x^{-2}$ ve $|R_1(x_1)|\le x^{-2}$ [kaynak] `:136-137`: kalan sınırı $l=\log x_1\ge x^{\varepsilon/12}$ ile uygulanır ($x_1=e^{l}$ tanım gereği).
5. $0<L$ [kaynak] `:138`.
6. $x^{-2}\le x^{-1/2+6\varepsilon}$ [kaynak] `:139-140`; üs koşulu $-2\le -1/2+6\varepsilon$ (`linarith`, $\varepsilon>0$'dan) [tahmin].
7. $x^\varepsilon x^{-2}\le x^{-1/2+6\varepsilon}$ [kaynak] `:141-143`: $x^\varepsilon x^{-2}=x^{\varepsilon-2}$; üs koşulu $\varepsilon-2\le -1/2+6\varepsilon$ (`linarith`) [tahmin].
8. $(x^\varepsilon)^6/x^{1/2} = x^{-1/2+6\varepsilon}$ [kaynak] `:144-146`: $x^{6\varepsilon-1/2}$'ye yazılır, `ring_nf` üsleri eşitler.
9. $R_{q_0}(x)=R_{q_0}(D.x)$ [kaynak] `:147`.
10. $\le \varphi(q_0)L^6/m + |R_{q_0}(x_1)| + L|R_1(x_1)|$ [kaynak] `:148-149` (S5).
11. $\le \varphi(q_0)(2x^\varepsilon)^6/x^{1/2} + x^{-2} + 2x^\varepsilon x^{-2}$ [kaynak] `:150-152`. `grw` alt adımları [tahmin]: 4. adımdaki iki sınır; $L\le2x^\varepsilon$ (hem $L^6$ hem $L$ çarpanında; $L>0$ gerekiyor); $m\ge x^{1/2}$ ile paydanın küçültülmesi ($x^{1/2}>0$).
12. $\le (64\varphi(q_0)+3)x^{-1/2+6\varepsilon}$ [kaynak] `:153-155`. İç adım [tahmin]: $(2x^\varepsilon)^6=64(x^\varepsilon)^6$, 8. adımla ilk terim $64\varphi(q_0)\,x^{-1/2+6\varepsilon}$; `linarith` 6. adım ($x^{-2}\le\cdot$) ve 7. adımın iki katını ($2x^\varepsilon x^{-2}\le 2\cdot$) toplar.

**Açıklayamadığım iç adımlar (P8):** 11. adımda `grw`'in yeniden yazma sırası ve pozitiflik yan koşullarını nasıl kapattığı; 12. adımda `mul_div_assoc` yeniden yazmalarından sonra hedefin tam biçimi (linarith'in gördüğü doğrusal biçim); `eventually_exists_data_scales` ve `eventually_abs_primeRemainder_exp_le`'nin ispatları (P8 kapsamında değil).

---

## P9 — Önerme S9 (`eventually_primeRemainder_le_rpow`, :200-235) ve iki yardımcı lemma

### P9a — `primeRemainder_sub_primeRemainder_floor_le` (:159-167)

**İddia.** $y\ge2$ ise $R_q(y)-R_q(\lfloor y\rfloor)\le 26/y$.

**Fikir.** Lipschitz-tipi sınır $|R_q(z)-R_q(y)|\le13(z-y)/y$ $[\lfloor y\rfloor,y]$ aralığına uygulanır; $y-\lfloor y\rfloor\le1$ ve $\lfloor y\rfloor\ge y/2$ ile $26/y$ elde edilir.

1. $\lfloor y\rfloor\le y$ [kaynak] `:161`.
2. $y<\lfloor y\rfloor+1$ [kaynak] `:162`.
3. $1\le\lfloor y\rfloor$ [kaynak] `:163`; `linarith`: $\lfloor y\rfloor > y-1\ge1$ [tahmin].
4. $R_q(y)-R_q(\lfloor y\rfloor)\le 13\,(y-\lfloor y\rfloor)/\lfloor y\rfloor$ [kaynak] `:164-165` (önce $u\le|u|$, sonra `abs_primeRemainder_sub_le`).
5. $\le 13\cdot\dfrac{1}{y/2}$ [kaynak] `:166`; `gcongr` iki hedef bırakır, `linarith` ile: $y-\lfloor y\rfloor\le1$ ve $y/2\le\lfloor y\rfloor$ (ikincisi $\lfloor y\rfloor>y-1\ge y/2$, $y\ge2$'den) [tahmin].
6. $=26/y$ [kaynak] `:167` (`field`).

### P9b — `natFloor_rpow_le_two_mul_rpow` (:170-181)

**İddia.** $y\ge2$, $-1\le t\le0$ ise $\lfloor y\rfloor^t\le 2y^t$.

**Fikir.** $t\le0$ olduğundan $u\mapsto u^t$ azalandır; $\lfloor y\rfloor\ge y/2$ verir $\lfloor y\rfloor^t\le (y/2)^t = y^t/2^t$; $t\ge-1$ olduğundan $2^t\ge 2^{-1}$, yani $y^t/2^t\le 2y^t$.

1. $0<y$ [kaynak] `:172`.
2. $y/2\le\lfloor y\rfloor$ [kaynak] `:173`; `linarith` $\lfloor y\rfloor>y-1$ ve $y\ge2$'den [tahmin].
3. $\lfloor y\rfloor^t\le(y/2)^t$ [kaynak] `:174` (pozitif olmayan üs ile azalanlık).
4. $=y^t/2^t$ [kaynak] `:175`.
5. $\le y^t/2^{-1}$ [kaynak] `:176-178`; `gcongr` hedefi: $2^{-1}\le2^t$, taban $1\le2$ ve $-1\le t$'den [tahmin].
6. $=2y^t$ [kaynak] `:179-181` ($2^{-1}=1/2$, `field`).

### P9c — Ana önerme (:200-235)

**İddia.** $18480\mid q_0$, $d$ asal, $d\equiv q_0/2-1 \pmod{q_0}$, $\varepsilon>0$ ise büyük reel $y$ için $R_{q_0}(y)\le y^{-1/2+\varepsilon}$.

**Fikir.** Verilerden `Parameters` yapısı kurulur. $7\delta\le\varepsilon$ olan küçük $\delta$ seçilir ve S8 tamsayılarda $R(n)\le C n^{t}$ verir ($C=64\varphi(q_0)+3$, $t=-1/2+6\delta$). Reel $y$'den $\lfloor y\rfloor$'a geçiş P9a ile $26/y$ hata getirir; P9b ile $\lfloor y\rfloor^t\le2y^t$ ve $26/y=26y^{-1}\le26y^t$. Böylece $R(y)\le(2C+26)y^t$; büyük $y$ için $2C+26\le y^\delta$ olduğundan $R(y)\le y^{t+\delta}=y^{-1/2+7\delta}\le y^{-1/2+\varepsilon}$.

1. $P$ parametreleri kurulur: $q_0$, $d$, $18480\mid q_0$, $d$ asal, ve kongrüans koşulu `dvd_two_mul_succ_and_not_dvd_succ` ile [kaynak] `:203-208` (çiftlik yan koşulu `omega`).
2. $\exists\,\delta$: $0<\delta<1/100$, $7\delta\le\varepsilon$ [kaynak] `:210-213`; $\delta=\min(1/200,\varepsilon/7)$; pozitiflik `positivity`, $\delta\le1/200<1/100$ ve $7\delta\le\varepsilon$ `linarith` ile [tahmin].
3. $C:=64\varphi(q_0)+3$ [kaynak] `:214`.
4. $t:=-1/2+6\delta$ [kaynak] `:215`.
5. $-1\le t$ [kaynak] `:216`; `linarith`: $\delta>0$ [tahmin].
6. $t\le0$ [kaynak] `:217`; `linarith`: $6\delta<6/100<1/2$ [tahmin].
7. Büyük $y$ için $R_{q_0}(\lfloor y\rfloor)\le C\lfloor y\rfloor^t$ [kaynak] `:218-219` (S8 ve $\lfloor y\rfloor\to\infty$).
8. Büyük $y$ için $2C+26\le y^\delta$ [kaynak] `:220-221` ($y^\delta\to\infty$).
9. 7, 8 ve $y\ge2$ birlikte; sabit $y$ ile devam [kaynak] `:222`.
10. $1\le y$ [kaynak] `:223`.
11. $0<y$ [kaynak] `:224`.
12. $R_{q_0}(y)\le R_{q_0}(\lfloor y\rfloor)+26/y$ [kaynak] `:225-227` (P9a).
13. $\le C\lfloor y\rfloor^t + 26\,y^{-1}$ [kaynak] `:228` (7. adım; $26/y=26y^{-1}$).
14. $\le C(2y^t)+26y^t$ [kaynak] `:229-231`; `gcongr` hedefleri: $\lfloor y\rfloor^t\le2y^t$ (P9b, açıkça verilmiş) ve $y^{-1}\le y^t$ ($y\ge1$, $-1\le t$) — ikincisinin kapatılışı [tahmin].
15. $=(2C+26)y^t$ [kaynak] `:232` (`ring`).
16. $\le y^\delta y^t$ [kaynak] `:233`; `gcongr`: 8. adım ve $y^t\ge0$ [tahmin].
17. $=y^{\delta+t}$ [kaynak] `:234`.
18. $\le y^{-1/2+\varepsilon}$ [kaynak] `:235`; üs koşulu $\delta+t=-1/2+7\delta\le-1/2+\varepsilon$ (`linarith`) [tahmin].

**Açıklayamadığım iç adımlar (P9):** 14. adımda `gcongr`'in $y^{-1}\le y^t$ hedefini hangi lemma ile kapattığı (yan hedefi kaynakta görünmüyor; varsayımlardan `gcongr_discharger`/assumption ile kapandığını tahmin ediyorum); P9a 5. adım ve P9b 5. adımda `gcongr`'in ürettiği yan hedeflerin tam listesi; 1. adımda `Parameters` yapısının başka alanlarının olup olmadığı (yalnız gösterilen beş alan doldurulmuş); `field` taktiklerinin iç normalizasyonu; atıf yapılan lemmaların (`abs_primeRemainder_sub_le`, `eventually_primeRemainder_natCast_le` dışındaki filtre lemmaları) ispatları.

---

## Özet

| İspat | Adım | [tahmin] |
|---|---|---|
| P5 | 12 | 2 |
| P8 | 12 | 4 |
| P9 (a+b+c) | 30 (6+6+18) | 10 (2+2+6) |
