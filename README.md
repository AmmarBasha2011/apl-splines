Last updated: 2026-12-06

# مكتبة splines للغة APL

مكتبة splines للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `splines`.

## التثبيت

```
عمار مكتبة تحميل splines
```

أو من داخل مشروعك:

```apl
استورد splines
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `splines`، فلازم تكون متسطبة:

```
pip install splines
```

## الكلمات اللي بتضيفها

**40 عنصراً عربياً** (الدوال: 40، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سبلينيس_بيرنستين` | `splines.Bernstein` | دالة |
| `سبلينيس_بيرنستين_باسيس` | `splines.Bernstein.basis` | دالة |
| `سبلينيس_بيرنستين_يفالوات` | `splines.Bernstein.evaluate` | دالة |
| `سبلينيس_بيسيويس_مونوتون_كوبيك` | `splines.PiecewiseMonotoneCubic` | دالة |
| `سبلينيس_جديد_جريد_ادابتير` | `splines.NewGridAdapter` | دالة |
| `سبلينيس_جديد_جريد_ادابتير_يفالوات` | `splines.NewGridAdapter.evaluate` | دالة |
| `سبلينيس_طبيعي` | `splines.Natural` | دالة |
| `سبلينيس_كاتمول_روم` | `splines.CatmullRom` | دالة |
| `سبلينيس_كواتيرنيون_باري_جولدمان` | `splines.quaternion.BarryGoldman` | دالة |
| `سبلينيس_كواتيرنيون_باري_جولدمان_يفالوات` | `splines.quaternion.BarryGoldman.evaluate` | دالة |
| `سبلينيس_كواتيرنيون_بيسيويس_سليرب` | `splines.quaternion.PiecewiseSlerp` | دالة |
| `سبلينيس_كواتيرنيون_بيسيويس_سليرب_يفالوات` | `splines.quaternion.PiecewiseSlerp.evaluate` | دالة |
| `سبلينيس_كواتيرنيون_دي_كاستيلجاو` | `splines.quaternion.DeCasteljau` | دالة |
| `سبلينيس_كواتيرنيون_دي_كاستيلجاو_يفالوات` | `splines.quaternion.DeCasteljau.evaluate` | دالة |
| `سبلينيس_كواتيرنيون_سكواد` | `splines.quaternion.Squad` | دالة |
| `سبلينيس_كواتيرنيون_سكواد_يفالوات` | `splines.quaternion.Squad.evaluate` | دالة |
| `سبلينيس_كواتيرنيون_سليرب` | `splines.quaternion.slerp` | دالة |
| `سبلينيس_كواتيرنيون_كاتمول_روم` | `splines.quaternion.CatmullRom` | دالة |
| `سبلينيس_كواتيرنيون_كانونيكاليزيد` | `splines.quaternion.canonicalized` | دالة |
| `سبلينيس_كواتيرنيون_كواتيرنيون` | `splines.quaternion.Quaternion` | دالة |
| `سبلينيس_كواتيرنيون_كواتيرنيون_دوت` | `splines.quaternion.Quaternion.dot` | دالة |
| `سبلينيس_كواتيرنيون_كواتيرنيون_كونجوجات` | `splines.quaternion.Quaternion.conjugate` | دالة |
| `سبلينيس_كواتيرنيون_كواتيرنيون_نورماليزيد` | `splines.quaternion.Quaternion.normalized` | دالة |
| `سبلينيس_كواتيرنيون_كوتشانيك_بارتيلس` | `splines.quaternion.KochanekBartels` | دالة |
| `سبلينيس_كواتيرنيون_ونيت_كواتيرنيون` | `splines.quaternion.UnitQuaternion` | دالة |
| `سبلينيس_كواتيرنيون_ونيت_كواتيرنيون_دوّر_فيكتور` | `splines.quaternion.UnitQuaternion.rotate_vector` | دالة |
| `سبلينيس_كواتيرنيون_ونيت_كواتيرنيون_روتاتيون_إلى` | `splines.quaternion.UnitQuaternion.rotation_to` | دالة |
| `سبلينيس_كواتيرنيون_ونيت_كواتيرنيون_سجل_طبّق` | `splines.quaternion.UnitQuaternion.log_map` | دالة |
| `سبلينيس_كواتيرنيون_ونيت_كواتيرنيون_فروم_اكسيس_انجل` | `splines.quaternion.UnitQuaternion.from_axis_angle` | دالة |
| `سبلينيس_كواتيرنيون_ونيت_كواتيرنيون_فروم_ونيت_كسيزو` | `splines.quaternion.UnitQuaternion.from_unit_xyzw` | دالة |
| `سبلينيس_كواتيرنيون_ونيت_كواتيرنيون_يكسب_طبّق` | `splines.quaternion.UnitQuaternion.exp_map` | دالة |
| `سبلينيس_كواتيرنيون_ونيت_كواتيرنيون_ينفيرس` | `splines.quaternion.UnitQuaternion.inverse` | دالة |
| `سبلينيس_كوبيك_هيرميت` | `splines.CubicHermite` | دالة |
| `سبلينيس_كوتشانيك_بارتيلس` | `splines.KochanekBartels` | دالة |
| `سبلينيس_مونوتون_كوبيك` | `splines.MonotoneCubic` | دالة |
| `سبلينيس_مونوتون_كوبيك_جلب_وقت` | `splines.MonotoneCubic.get_time` | دالة |
| `سبلينيس_مونوميال` | `splines.Monomial` | دالة |
| `سبلينيس_مونوميال_يفالوات` | `splines.Monomial.evaluate` | دالة |
| `سبلينيس_ونيت_سبيد_ادابتير` | `splines.UnitSpeedAdapter` | دالة |
| `سبلينيس_ونيت_سبيد_ادابتير_يفالوات` | `splines.UnitSpeedAdapter.evaluate` | دالة |
