body='''<div class="app">
<header class="top"><div class="brand"><div class="logo"></div><div><h1>فوکوس</h1><small>برنامه‌ریز شخصی و مدیریت اجرا</small></div></div>
<nav class="tabs"><a class="on">مراقبه</a><a>مشارطه</a><a>محاسبه</a><a>پروژه‌ها</a><a>بایگانی</a></nav><button class="btn pri">+ تسک جدید</button></header>
<div class="grid">
<section class="win main"><div class="tb"><i></i><i></i><i></i><b>جمعه ۲۷ آذر ۱۴۰۵</b><span class="wb">▁ ▢ ✕</span></div>
<div class="bd"><div class="tl">
<div class="row"><em>۰۸:۰۰</em><div class="blk c1"><b>مطالعه عمیق</b><small>فصل ۳ کتاب معماری نرم‌افزار · ۹۰ دقیقه</small></div></div>
<div class="row"><em>۱۰:۰۰</em><div class="blk c2"><b>جلسه هفتگی تیم</b><small>مرور اسپرینت · ۴۵ دقیقه</small></div></div>
<div class="row"><em>۱۱:۰۰</em><div class="blk c3"><b>طراحی صفحه ورود</b><small>پروژه فوکوس · ۱۲۰ دقیقه</small></div></div>
<div class="row"><em>۱۳:۰۰</em><div class="blk c4"><b>ناهار و پیاده‌روی</b><small>استراحت · ۶۰ دقیقه</small></div></div>
<div class="row"><em>۱۴:۰۰</em><div class="blk c1"><b>پاسخ به ایمیل‌ها</b><small>اداری · ۳۰ دقیقه</small></div></div>
<div class="row"><em>۱۶:۰۰</em><div class="blk c2"><b>تمرین زبان</b><small>مکالمه · ۴۵ دقیقه</small></div></div></div></div></section>
<aside class="side">
<section class="win"><div class="tb"><i></i><i></i><i></i><b>چه خبر؟</b></div><div class="bd"><div class="inp">امروز چه کاری را پیش بردی؟</div><button class="btn pri wide">ثبت خبر</button></div></section>
<section class="win"><div class="tb"><i></i><i></i><i></i><b>تعهدات امروز</b><span class="wb">۳ تسک</span></div><div class="bd">
<label class="chk"><u class="on">✓</u>تمام کردن گزارش ماهانه</label><label class="chk"><u class="on">✓</u>تماس با مشاور</label><label class="chk"><u></u>مرور پیشنهاد پروژه</label></div></section>
<section class="win"><div class="tb"><i></i><i></i><i></i><b>در حال انجام</b></div><div class="bd"><div class="now"><b>طراحی صفحه ورود</b><div class="bar"><span style="width:72%"></span></div><small>۷۲٪ · ۱ ساعت و ۱۸ دقیقه مانده</small></div></div></section>
<section class="win"><div class="tb"><i></i><i></i><i></i><b>عادت‌ها</b></div><div class="bd"><div class="hab"><span>🏃 ورزش</span><span class="dots"><s class=f></s><s class=f></s><s class=f></s><s></s><s class=f></s><s class=f></s><s></s></span></div><div class="hab"><span>📖 مطالعه</span><span class="dots"><s class=f></s><s class=f></s><s class=f></s><s class=f></s><s class=f></s><s></s><s></s></span></div></div></section>
</aside></div></div>'''
common='''*{box-sizing:border-box}body{margin:0;font:14px/1.7 Vazirmatn,Tahoma,sans-serif;color:var(--ink);background:var(--bg)}
.app{max-width:1200px;margin:auto;padding:22px}.top{display:flex;align-items:center;gap:16px;margin-bottom:20px;flex-wrap:wrap}
.brand{display:flex;gap:10px;align-items:center}h1{margin:0;font-size:24px;line-height:1.2}small{color:var(--mu);font-size:11.5px}
.logo{width:44px;height:44px;border-radius:50%;background:var(--a1);border:var(--bw) solid var(--ink);display:grid;place-items:center}.logo:after{content:"";width:16px;height:16px;border-radius:50%;background:var(--a3);border:var(--bw) solid var(--ink)}
.tabs{display:flex;gap:6px;margin-inline-start:auto;flex-wrap:wrap}.tabs a{padding:6px 16px;border:var(--bw) solid var(--ink);background:var(--surface);border-radius:var(--r);font-weight:700;cursor:pointer}.tabs a.on{background:var(--a2)}
.btn{font:inherit;font-weight:800;padding:8px 18px;border:var(--bw) solid var(--ink);border-radius:var(--r);background:var(--surface);box-shadow:var(--sh);color:var(--ink)}.btn.pri{background:var(--a3)}.wide{width:100%;margin-top:10px}
.grid{display:grid;grid-template-columns:1.7fr 1fr;gap:20px}@media(max-width:860px){.grid{grid-template-columns:1fr}}.side{display:flex;flex-direction:column;gap:20px}
.win{background:var(--surface);border:var(--bw) solid var(--ink);border-radius:var(--rw);box-shadow:var(--shw);overflow:hidden}
.tb{display:flex;align-items:center;gap:6px;padding:8px 12px;border-bottom:var(--bw) solid var(--ink);background:var(--tbc)}.tb b{margin-inline-start:6px;font-weight:800}.wb{color:#000;margin-inline-start:auto;font-size:12px;font-weight:700;background:var(--surface);border:2px solid var(--ink);border-radius:6px;padding:0 8px}
.tb i{width:13px;height:13px;border-radius:50%;border:2px solid var(--ink);background:var(--a3)}.tb i:nth-child(2){background:var(--a4)}.tb i:nth-child(3){background:var(--a5)}
.bd{padding:14px}.row{display:flex;gap:12px;align-items:stretch;margin-bottom:10px}.row em{font-style:normal;font-weight:800;width:46px;padding-top:8px;color:var(--mu)}
.blk{flex:1;border:var(--bw) solid var(--ink);border-radius:var(--r);padding:7px 12px;box-shadow:var(--sh)}.blk b{display:block}.blk small{color:inherit;opacity:.7}
.c1{background:var(--a1)}.c2{background:var(--a2)}.c3{background:var(--a4)}.c4{background:var(--a5)}
.inp{border:var(--bw) solid var(--ink);border-radius:var(--r);padding:10px;min-height:64px;color:var(--mu);background:var(--bg)}
.chk{display:flex;gap:10px;align-items:center;padding:6px 0;font-weight:600}.chk u{width:22px;height:22px;border:var(--bw) solid var(--ink);border-radius:6px;display:grid;place-items:center;text-decoration:none;font-size:13px;background:var(--surface)}.chk u.on{background:var(--a5)}
.bar{height:16px;border:var(--bw) solid var(--ink);border-radius:99px;margin:8px 0;overflow:hidden;background:var(--surface)}.bar span{display:block;height:100%;background:repeating-linear-gradient(-45deg,var(--a3) 0 8px,var(--a1) 8px 16px)}
.hab{display:flex;justify-content:space-between;align-items:center;padding:6px 0;font-weight:700}.dots{display:flex;gap:4px}.dots s{width:16px;height:16px;border:2px solid var(--ink);border-radius:5px;background:var(--surface)}.dots s.f{background:var(--a5)}
'''
themes={
'a-pop-windows':('پاپ ویندوز','''
:root{--bg:#e2d4fa;--surface:#fbf5ee;--ink:#1b1b1b;--mu:#7a6f8c;--a1:#c9b6fb;--a2:#69cdfa;--a3:#fd6fb7;--a4:#fdd23d;--a5:#7ad88b;--bw:2.5px;--r:14px;--rw:22px;--sh:0 3px 0 rgba(0,0,0,.25);--shw:6px 7px 0 #7a56d6;--tbc:#8d6fe8;color-scheme:light}
.tb{color:#fff}.tb b{text-shadow:0 1px 0 rgba(0,0,0,.3)}.tabs a.on{background:var(--a3)}.btn.pri{background:var(--a4)}.logo{background:var(--a3)}'''),
'b-retro-os':('سیستم‌عامل قدیمی','''
:root{--bg:#f4ecd8;--surface:#fffbee;--ink:#23201c;--mu:#8a8068;--a1:#bfe0ef;--a2:#f7c873;--a3:#e9728f;--a4:#a9d68b;--a5:#87c46a;--bw:2px;--r:6px;--rw:6px;--sh:2px 2px 0 var(--ink);--shw:4px 4px 0 var(--ink);--tbc:#5f9ec4}
body{background-image:radial-gradient(#d9cdb0 1.2px,transparent 1.2px);background-size:18px 18px}
.win:nth-child(2) .tb,.side .win:nth-child(2) .tb{background:#f0b44c}.side .win:nth-child(3) .tb{background:#e9728f}.side .win:nth-child(4) .tb{background:#8fcf79}.side .win:nth-child(1) .tb{background:#5f9ec4}
.tb i{border-radius:2px;background:var(--surface);width:11px;height:11px}.tb i:nth-child(n){background:var(--surface)}.tb b{font-size:13px}h1{font-family:"Courier New",monospace;letter-spacing:-1px}.logo{border-radius:6px}.tabs a{border-radius:4px;box-shadow:2px 2px 0 var(--ink)}.tabs a.on{background:var(--a2);box-shadow:none;transform:translate(2px,2px)}'''),
'c-neo-pastel':('نئو بروتالیست پاستلی','''
:root{--bg:#eeeeee;--surface:#fff;--ink:#000;--mu:#6d6d6d;--a1:#f5c6d6;--a2:#cfd0f5;--a3:#ffdc8a;--a4:#c6e8d2;--a5:#a9dcba;--bw:2px;--r:8px;--rw:10px;--sh:3px 3px 0 #000;--shw:5px 5px 0 #000;--tbc:#fff}
.tb{border-bottom:var(--bw) solid #000}.tb i{display:none}.tb b{font-size:16px;margin:0}.top{background:#fff;border:2px solid #000;border-radius:12px;padding:12px 16px;box-shadow:5px 5px 0 #000}
.side .win:nth-child(1) .bd{background:var(--a2)}.side .win:nth-child(3) .bd{background:var(--a1)}.side .win:nth-child(4) .bd{background:var(--a4)}.side .win:nth-child(2) .bd{background:#fff}.btn.pri{background:#000;color:#fff;box-shadow:3px 3px 0 var(--a3)}.tabs a.on{background:#000;color:#fff}.logo{background:var(--a2)}'''),
}
for k,(t,css) in themes.items():
    open(k+'.html','w').write(f'<!doctype html><html lang="fa" dir="rtl"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t}</title><link href="https://fonts.googleapis.com/css2?family=Vazirmatn:wght@400;600;800&display=swap" rel="stylesheet"><style>{common}{css}</style>{body}')

top=open('top.tmp').read()
def proj(name,desc,pct,t,d,m,c):
    return f'<section class="win pc"><div class="tb"><i></i><i></i><i></i><b>{name}</b><span class="wb">{pct}٪</span></div><div class="bd {c}"><p>{desc}</p><div class="bar"><span style="width:{pct}%"></span></div><div class="meta"><span>📋 {t} تسک</span><span>✅ {d} انجام‌شده</span><span>⏱ {m} ساعت</span></div></div></section>'
P=[('فوکوس: بازطراحی اپ','طراحی ظاهر جدید و همگام‌سازی ابری',72,24,17,38,'c1'),('یادگیری زبان آلمانی','رسیدن به سطح B1 تا پایان بهار',45,40,18,64,'c2'),('کتاب معماری نرم‌افزار','مطالعه و خلاصه‌نویسی ۱۲ فصل',58,12,7,21,'c3'),('سفر زمستانی','برنامه‌ریزی مسیر، اقامت و بلیط',30,10,3,6,'c4'),('کارهای اداری','مالیات، بیمه و قبض‌ها',85,14,12,9,'c1'),('وب‌سایت شخصی','نمونه‌کارها و وبلاگ',20,15,3,11,'c2')]
cards=''.join(proj(*p) for p in P)
def col(t,items,c): return f'<div class="kc"><h3 class="{c}">{t}<span>{len(items)}</span></h3>'+''.join(f'<div class="tk"><b>{a}</b><small>{b}</small></div>' for a,b in items)+'</div>'
kan=col('برای انجام',[('طراحی صفحه بایگانی','اولویت بالا · ۲ ساعت'),('تست روی موبایل','اولویت متوسط · ۱ ساعت'),('نوشتن راهنما','اولویت کم · ۳۰ دقیقه')],'c1')+col('در حال انجام',[('طراحی صفحه ورود','اولویت بالا · ۷۲٪'),('همگام‌سازی چنددستگاهی','اولویت بالا · ۴۰٪')],'c4')+col('انجام‌شده',[('اتصال به Supabase','دیروز'),('صفحه پروژه‌ها','۳ روز پیش'),('پشتیبان‌گیری','هفته پیش'),('حالت تاریک','هفته پیش')],'c3')
pbody=f'<div class="app"><header class="top">{top}</header><h2 class="h2">پروژه‌ها <small>۶ پروژه فعال</small></h2><div class="pgrid">{cards}</div><h2 class="h2">برد پروژه: فوکوس <small>بازطراحی اپ</small></h2><div class="kan">{kan}</div></div>'
extra='''.h2{margin:24px 0 14px;font-size:20px}.pgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:20px}.pc .bd{padding:14px}.pc p{margin:0 0 4px;color:var(--ink);opacity:.8;font-size:13px}.meta{display:flex;gap:12px;font-size:12px;font-weight:700;flex-wrap:wrap}
.kan{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}@media(max-width:860px){.kan{grid-template-columns:1fr}}.kc{background:var(--surface);border:var(--bw) solid var(--ink);border-radius:var(--rw);box-shadow:var(--shw);padding:12px;display:flex;flex-direction:column;gap:10px}
.kc h3{margin:0;padding:6px 12px;border:var(--bw) solid var(--ink);border-radius:var(--r);display:flex;justify-content:space-between;font-size:14px}.tk{border:var(--bw) solid var(--ink);border-radius:var(--r);padding:8px 12px;background:var(--bg);box-shadow:var(--sh)}.tk b{display:block}'''
for k,(t,css) in themes.items():
    open('projects-'+k[0]+'.html','w').write(f'<!doctype html><html lang="fa" dir="rtl"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>پروژه‌ها · {t}</title><link href="https://fonts.googleapis.com/css2?family=Vazirmatn:wght@400;600;800&display=swap" rel="stylesheet"><style>{common}{css}{extra}</style>{pbody}')
