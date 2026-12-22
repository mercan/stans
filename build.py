# -*- coding: utf-8 -*-
"""Writes the public pages (privacy, terms, support) in English and Turkish. Run: python3 build.py"""
import io, html

OWNER = "Meloryn Labs"
MAIL = "info@meloryn.app"
DATE = {"en": "22 December 2026", "tr": "22 Aralık 2026"}

CSS = """
:root{color-scheme:light dark;--bg:#f1f1ec;--fg:#0e0f11;--muted:#565c63;--line:#d2d2ca;--card:#fff;--accent:#3a4e00}
@media (prefers-color-scheme:dark){:root{--bg:#0b0c0e;--fg:#f4f5f6;--muted:#a6acb3;--line:#30343a;--card:#16181b;--accent:#d4ff3a}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:17px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
main{max-width:720px;margin:0 auto;padding:32px 20px 80px}
header{display:flex;justify-content:space-between;align-items:baseline;gap:16px;flex-wrap:wrap;border-bottom:1px solid var(--line);padding-bottom:16px;margin-bottom:8px}
.brand{font-weight:900;font-style:italic;font-size:22px;letter-spacing:-.02em;color:var(--fg);text-decoration:none}
nav a{color:var(--muted);text-decoration:none;margin-left:16px;font-size:15px}nav a:first-child{margin-left:0}nav a[aria-current]{color:var(--fg);font-weight:600}
h1{font-size:34px;line-height:1.15;margin:32px 0 4px;letter-spacing:-.02em}h2{font-size:20px;margin:36px 0 8px}
p,li{color:var(--fg)}.date{color:var(--muted);font-size:15px;margin:0 0 24px}a{color:var(--accent)}
ul{padding-left:22px}li{margin:6px 0}table{width:100%;border-collapse:collapse;margin:12px 0;font-size:15px}
th,td{text-align:left;vertical-align:top;padding:10px 12px;border-bottom:1px solid var(--line)}th{color:var(--muted);font-weight:600}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px;margin:20px 0}
footer{margin-top:56px;padding-top:16px;border-top:1px solid var(--line);color:var(--muted);font-size:14px}
"""

NAV = {
    "en": [("index.html", "Home"), ("privacy.html", "Privacy"), ("terms.html", "Terms"), ("support.html", "Support")],
    "tr": [("tr/index.html", "Ana Sayfa"), ("tr/gizlilik.html", "Gizlilik"), ("tr/kosullar.html", "Koşullar"), ("tr/destek.html", "Destek")],
}
# The same page in the other language, by position in NAV.
def page(lang, slot, title, body):
    root = "" if lang == "en" else "../"
    other = "tr" if lang == "en" else "en"
    nav = "".join('<a href="%s%s"%s>%s</a>' % (root, href, ' aria-current="page"' if i == slot else "", label) for i, (href, label) in enumerate(NAV[lang]))
    switch = '<a href="%s%s" lang="%s">%s</a>' % (root, NAV[other][slot][0], other, "Türkçe" if other == "tr" else "English")
    doc = u"""<!doctype html>
<html lang="%s"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>%s · Stans</title><style>%s</style></head><body><main>
<header><a class="brand" href="%s%s">Stans</a><nav>%s%s</nav></header>
%s
<footer>© 2026 %s · <a href="mailto:%s">%s</a></footer>
</main></body></html>
""" % (lang, html.escape(title), CSS, root, NAV[lang][0][0], nav, switch, body, OWNER, MAIL, MAIL)
    path = NAV[lang][slot][0]
    io.open(path, "w", encoding="utf-8").write(doc)

mail = '<a href="mailto:%s">%s</a>' % (MAIL, MAIL)

# ---------- English ----------
page("en", 0, "Stans", u"""
<h1>Stans: AI Car Mods</h1>
<p class="date">An app by %s</p>
<p>Take a photo of your own car and see it with new wheels, paint, wraps, a lowered stance, a body kit or a whole style pack. Then place it in a cinematic scene as a photo or a short video.</p>
<div class="card"><p><a href="privacy.html">Privacy Policy</a> · <a href="terms.html">Terms of Use</a> · <a href="support.html">Support</a></p></div>
""" % OWNER)

page("en", 1, "Privacy Policy", u"""
<h1>Privacy Policy</h1><p class="date">Last updated: %(date)s</p>
<p>This policy explains what the Stans app ("Stans", "the app") collects, why, and what you can do about it. Stans is operated by %(owner)s ("we"). Questions: %(mail)s.</p>

<h2>The short version</h2>
<ul>
<li>You use Stans without creating a profile: no name, email or phone number is asked for.</li>
<li>Your photos are used only to make the picture or video you asked for, and to check that they follow our content rules.</li>
<li>Location and camera details inside a photo are removed on your phone before it is uploaded.</li>
<li>You can delete any work, or your whole account with everything in it, from inside the app.</li>
<li>We do not sell your data.</li>
</ul>

<h2>What we collect</h2>
<table>
<tr><th>Data</th><th>Why</th></tr>
<tr><td>Photos you add (your car, a part, a second car) and the pictures and videos made from them</td><td>To make and show your results and keep them in your garage</td></tr>
<tr><td>Your choices for each result (which wheels, colour, scene and so on) and, for a custom request, the text you typed</td><td>To make the result and show what was asked for</td></tr>
<tr><td>Results of our automatic content checks. If a request is blocked: the reason, the time and, for a custom request, the text you typed</td><td>To keep harmful content out and to act on repeated violations</td></tr>
<tr><td>Reports you send: the reason, your note and which result it is about</td><td>To review what you reported</td></tr>
<tr><td>An anonymous account ID created by our server</td><td>To keep your garage, credits and purchases together</td></tr>
<tr><td>Credit balance and purchase records (product, time, status)</td><td>To give you what you bought and to handle refunds</td></tr>
<tr><td>Push notification token, platform and app language</td><td>To tell you when a result is ready, if you allow notifications</td></tr>
<tr><td>Usage events: which screens are opened, whether a generation started, succeeded or failed, which kinds of change were chosen</td><td>To understand what works and fix what does not</td></tr>
<tr><td>Device information: platform, OS version, device model, app version, language, time zone</td><td>To fix problems and to measure installs that come from ads</td></tr>
<tr><td>Advertising identifier, only if you allow tracking when your phone asks</td><td>To measure which ads lead to installs</td></tr>
</table>
<p>Our usage events never contain your photos or the text of a custom request, only its length.</p>

<h2 id="content-checks">Automatic content checks</h2>
<p>The text you type, the photos you add and the finished pictures are checked automatically for sexual, violent, hateful and other harmful content. For a clip we check the picture it starts from. The check also looks for faces and estimates their age, only to turn away photos that are about a person rather than a vehicle and to protect children. We do not use this to find out who someone is. A photo or request that does not pass is not used to make a picture.</p>

<h2>Who helps us process it</h2>
<p>We share data with these service providers only as far as they need it to do their job for us:</p>
<table>
<tr><th>Provider</th><th>What it receives</th><th>Purpose</th></tr>
<tr><td>kie.ai (AI model provider)</td><td>The photos and instructions for a generation, and the finished picture</td><td>Making the picture or video, and checking photos, text and results for harmful content</td></tr>
<tr><td>Apple</td><td>Purchase and subscription data</td><td>Payments through the App Store</td></tr>
<tr><td>RevenueCat</td><td>Anonymous account ID and purchase data</td><td>Keeping subscriptions and credit packs in sync</td></tr>
<tr><td>PostHog (hosted in the EU)</td><td>Anonymous account ID and usage events</td><td>Product analytics</td></tr>
<tr><td>Meta</td><td>Install and purchase events; the advertising identifier only with your permission</td><td>Measuring ads</td></tr>
<tr><td>Expo</td><td>Push notification token and message</td><td>Delivering notifications</td></tr>
</table>

<h2>How long we keep it</h2>
<ul>
<li>Photos and results stay until you delete the work or your account.</li>
<li>Deleting a work removes its files from our servers.</li>
<li>Records of blocked requests, with their text, are deleted after 30 days. Reports you send are kept until you delete your account.</li>
<li>Deleting your account removes your photos, results, garage, reports, records of blocked requests, push token and account record. Purchase records we must keep for tax or accounting reasons are kept only as long as the law requires.</li>
</ul>

<h2>Your choices</h2>
<ul>
<li><b>Delete a work:</b> open it in your garage and choose delete.</li>
<li><b>Delete your account:</b> Settings → Delete account. This cannot be undone.</li>
<li><b>Notifications and tracking:</b> change them any time in your phone's Settings.</li>
<li><b>Access, correction, objection:</b> write to %(mail)s. Depending on where you live (for example under GDPR or KVKK) you may have further rights, including to complain to your data protection authority.</li>
</ul>

<h2>Children</h2>
<p>Stans is not directed to children under 13 and we do not knowingly collect their data.</p>

<h2>Changes</h2>
<p>If this policy changes in a way that matters, we will update the date above and say so in the app.</p>

<h2>Contact</h2>
<p>%(owner)s · %(mail)s</p>
""" % {"date": DATE["en"], "owner": OWNER, "mail": mail})

page("en", 2, "Terms of Use", u"""
<h1>Terms of Use</h1><p class="date">Last updated: %(date)s</p>
<p>By using Stans you agree to these terms. If you do not agree, please do not use the app. Stans is operated by %(owner)s.</p>

<h2>What Stans does</h2>
<p>Stans uses AI to show how a car could look with modifications and to place it in scenes as pictures and short videos. Results are previews of a look. They are not fitment advice, and they do not say that a modification is safe, legal or possible on your car.</p>

<h2>Your photos and results</h2>
<ul>
<li>Use photos you have the right to use.</li>
<li>You keep your rights in your photos. You give us permission to process them only to make and store your results.</li>
<li>You may use your results for personal and commercial purposes. AI output can resemble other pictures; you are responsible for how you use it.</li>
</ul>

<h2>Acceptable use</h2>
<p>Do not use Stans to make unlawful, hateful, sexual or misleading content, to imitate real brands or number plates in order to deceive, or to interfere with the service. We may refuse a request or close an account that breaks these rules.</p>
<ul>
<li>Do not use photos of people to make or change pictures of them. Stans is for vehicles and their parts.</li>
<li>Text, photos and results are checked automatically. What breaks these rules is blocked and not charged.</li>
<li>If your requests are blocked repeatedly, making pictures is paused for your account. If you think this is a mistake, write to us.</li>
<li>You can report any result with the Report button under it. We review reports and may remove a result or suspend an account.</li>
</ul>

<h2>Credits, subscriptions and purchases</h2>
<ul>
<li>Making a picture or a video costs credits. The cost is shown before you confirm.</li>
<li>Stans Pro is an auto-renewing subscription that gives credits every week. Plan credits refresh each week and do not carry over.</li>
<li>Credits from packs do not expire while your account exists.</li>
<li>Payment is charged to your Apple Account. A subscription renews unless you cancel at least 24 hours before the period ends. Manage or cancel it in your App Store account settings.</li>
<li>If a generation fails, its credits are returned. Refunds for purchases are handled by Apple under its own rules.</li>
<li>Credits have no cash value and cannot be transferred.</li>
</ul>

<h2>Availability</h2>
<p>We try to keep Stans running, but we do not promise that it will always be available or that every result will match what you expected.</p>

<h2>Liability</h2>
<p>Stans is provided "as is". To the extent the law allows, %(owner)s is not liable for indirect or consequential loss, or for decisions you make based on a result, such as buying or fitting parts.</p>

<h2>Changes and law</h2>
<p>We may update these terms; the date above shows the latest version. These terms are governed by the laws of the Republic of Türkiye, without limiting consumer rights you have where you live. Apple's standard licence agreement also applies to your use of the app.</p>

<h2>Contact</h2>
<p>%(owner)s · %(mail)s</p>
""" % {"date": DATE["en"], "owner": OWNER, "mail": mail})

page("en", 3, "Support", u"""
<h1>Support</h1><p class="date">We usually answer within two working days.</p>
<div class="card"><p>Write to %(mail)s. It helps if you say what you were trying to do and, if a result looked wrong, which change or scene you chose.</p></div>

<h2>Common questions</h2>
<h2 style="font-size:17px;margin-top:20px">A result did not come out as I expected</h2>
<p>A clear, well-lit photo that shows the whole car from a front or rear three-quarter angle works best. Try one change at a time if several together look off.</p>
<h2 style="font-size:17px;margin-top:20px">A generation failed. Did I lose credits?</h2>
<p>No. Credits for a failed or cancelled generation are returned automatically.</p>
<h2 style="font-size:17px;margin-top:20px">How do I cancel Stans Pro?</h2>
<p>On your iPhone: Settings → your name → Subscriptions → Stans. Refunds are handled by Apple at <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.</p>
<h2 style="font-size:17px;margin-top:20px">I bought something but it does not show</h2>
<p>Open Stans Pro in the app and tap Restore. If that does not help, write to us.</p>
<h2 style="font-size:17px;margin-top:20px">How do I delete my data?</h2>
<p>Delete a single work from your garage, or everything with Settings → Delete account.</p>
""" % {"mail": mail})

# ---------- Türkçe ----------
import os
os.makedirs("tr", exist_ok=True)
page("tr", 0, "Stans", u"""
<h1>Stans: AI Araç Modifiye</h1>
<p class="date">%s uygulaması</p>
<p>Kendi aracının fotoğrafını çek; yeni jantla, boyayla, kaplamayla, basık duruşla, body kit ya da bütün bir stil paketiyle nasıl görüneceğine bak. Sonra onu sinematik bir sahneye fotoğraf ya da kısa video olarak yerleştir.</p>
<div class="card"><p><a href="gizlilik.html">Gizlilik Politikası</a> · <a href="kosullar.html">Kullanım Koşulları</a> · <a href="destek.html">Destek</a></p></div>
""" % OWNER)

page("tr", 1, "Gizlilik Politikası", u"""
<h1>Gizlilik Politikası</h1><p class="date">Son güncelleme: %(date)s</p>
<p>Bu metin, Stans uygulamasının hangi verileri neden topladığını ve senin neler yapabileceğini anlatır. Stans'ı %(owner)s işletir. Soruların için: %(mail)s.</p>

<h2>Kısaca</h2>
<ul>
<li>Stans'ı profil oluşturmadan kullanırsın: ad, e-posta ya da telefon numarası istenmez.</li>
<li>Fotoğrafların yalnızca istediğin görseli ya da videoyu üretmek ve içerik kurallarımıza uyduğunu denetlemek için kullanılır.</li>
<li>Fotoğrafın içindeki konum ve kamera bilgileri yüklenmeden önce telefonunda silinir.</li>
<li>Her çalışmayı ya da hesabını içindeki her şeyle birlikte uygulamadan silebilirsin.</li>
<li>Verilerini satmayız.</li>
</ul>

<h2>Topladığımız veriler</h2>
<table>
<tr><th>Veri</th><th>Neden</th></tr>
<tr><td>Eklediğin fotoğraflar (aracın, bir parça, ikinci araç) ve bunlardan üretilen görsel ve videolar</td><td>Sonuçlarını üretmek, göstermek ve garajında saklamak için</td></tr>
<tr><td>Her sonuç için seçimlerin (jant, renk, sahne vb.) ve özel istekte yazdığın metin</td><td>Sonucu üretmek ve ne istendiğini göstermek için</td></tr>
<tr><td>Otomatik içerik denetiminin sonuçları. Bir istek engellenirse: nedeni, zamanı ve özel istekte yazdığın metin</td><td>Zararlı içeriği engellemek ve tekrarlanan ihlallere karşı işlem yapmak için</td></tr>
<tr><td>Gönderdiğin bildirimler: neden, notun ve hangi sonuçla ilgili olduğu</td><td>Bildirdiğin konuyu incelemek için</td></tr>
<tr><td>Sunucumuzun oluşturduğu anonim hesap kimliği</td><td>Garajını, kredilerini ve satın almalarını bir arada tutmak için</td></tr>
<tr><td>Kredi bakiyesi ve satın alma kayıtları (ürün, zaman, durum)</td><td>Satın aldığını vermek ve iadeleri işlemek için</td></tr>
<tr><td>Bildirim belirteci, platform ve uygulama dili</td><td>Bildirimlere izin verdiysen sonuç hazır olduğunda haber vermek için</td></tr>
<tr><td>Kullanım olayları: hangi ekranların açıldığı, üretimin başlayıp başlamadığı, başarılı ya da hatalı bittiği, hangi değişiklik türlerinin seçildiği</td><td>Neyin işe yaradığını anlamak ve sorunları gidermek için</td></tr>
<tr><td>Cihaz bilgisi: platform, işletim sistemi sürümü, cihaz modeli, uygulama sürümü, dil, saat dilimi</td><td>Sorunları gidermek ve reklamdan gelen kurulumları ölçmek için</td></tr>
<tr><td>Reklam kimliği, yalnızca telefonun sorduğunda izlemeye izin verirsen</td><td>Hangi reklamların kuruluma yol açtığını ölçmek için</td></tr>
</table>
<p>Kullanım olaylarımız fotoğraflarını ya da özel isteğinin metnini içermez; yalnızca metnin uzunluğunu içerir.</p>

<h2 id="icerik-denetimi">Otomatik içerik denetimi</h2>
<p>Yazdığın metin, eklediğin fotoğraflar ve hazırlanan görseller cinsel, şiddet içeren, nefret içeren ve diğer zararlı içeriklere karşı otomatik olarak denetlenir. Videolarda, videonun başladığı görsel denetlenir. Denetim yüz olup olmadığına da bakar ve yaşını tahmin eder; bunu yalnızca araç yerine insanı konu alan fotoğrafları geri çevirmek ve çocukları korumak için yaparız. Bir kişinin kim olduğunu bulmak için kullanmayız. Denetimden geçmeyen fotoğraf ya da istekten görsel üretilmez.</p>

<h2>Veriyi işlememize yardım edenler</h2>
<p>Verileri şu hizmet sağlayıcılarla, yalnızca bizim için işlerini yapmalarına yetecek kadar paylaşırız:</p>
<table>
<tr><th>Sağlayıcı</th><th>Ne alır</th><th>Amaç</th></tr>
<tr><td>kie.ai (yapay zeka modeli sağlayıcısı)</td><td>Bir üretimin fotoğrafları ve yönergeleri ile hazırlanan görsel</td><td>Görseli ya da videoyu üretmek; fotoğraf, metin ve sonuçları zararlı içeriğe karşı denetlemek</td></tr>
<tr><td>Apple</td><td>Satın alma ve abonelik verisi</td><td>App Store üzerinden ödeme</td></tr>
<tr><td>RevenueCat</td><td>Anonim hesap kimliği ve satın alma verisi</td><td>Abonelik ve kredi paketlerini eşitlemek</td></tr>
<tr><td>PostHog (AB'de barındırılır)</td><td>Anonim hesap kimliği ve kullanım olayları</td><td>Ürün analitiği</td></tr>
<tr><td>Meta</td><td>Kurulum ve satın alma olayları; reklam kimliği yalnızca izninle</td><td>Reklam ölçümü</td></tr>
<tr><td>Expo</td><td>Bildirim belirteci ve bildirim metni</td><td>Bildirimleri iletmek</td></tr>
</table>

<h2>Ne kadar saklarız</h2>
<ul>
<li>Fotoğraflar ve sonuçlar, çalışmayı ya da hesabını silene kadar saklanır.</li>
<li>Bir çalışmayı silmek, dosyalarını sunucularımızdan da siler.</li>
<li>Engellenen isteklerin kayıtları, metinleriyle birlikte 30 gün sonra silinir. Gönderdiğin bildirimler hesabını silene kadar saklanır.</li>
<li>Hesabını silmek fotoğraflarını, sonuçlarını, garajını, bize gönderdiğin bildirimleri, engellenen isteklerin kayıtlarını, bildirim belirtecini ve hesap kaydını siler. Vergi ya da muhasebe nedeniyle tutmak zorunda olduğumuz satın alma kayıtları yalnızca yasanın gerektirdiği süre kadar saklanır.</li>
</ul>

<h2>Seçeneklerin</h2>
<ul>
<li><b>Bir çalışmayı silmek:</b> garajında aç ve sil.</li>
<li><b>Hesabını silmek:</b> Ayarlar → Hesabı sil. Bu işlem geri alınamaz.</li>
<li><b>Bildirim ve izleme:</b> telefonunun Ayarlar bölümünden istediğin zaman değiştirebilirsin.</li>
<li><b>Erişim, düzeltme, itiraz:</b> %(mail)s adresine yaz. Yaşadığın yere göre (örneğin KVKK ya da GDPR kapsamında) veri koruma kurumuna şikayet dahil başka hakların da olabilir.</li>
</ul>

<h2>Çocuklar</h2>
<p>Stans 13 yaşından küçük çocuklara yönelik değildir ve onların verisini bilerek toplamayız.</p>

<h2>Değişiklikler</h2>
<p>Bu metin önemli biçimde değişirse yukarıdaki tarihi günceller ve uygulamada duyururuz.</p>

<h2>İletişim</h2>
<p>%(owner)s · %(mail)s</p>
""" % {"date": DATE["tr"], "owner": OWNER, "mail": mail})

page("tr", 2, "Kullanım Koşulları", u"""
<h1>Kullanım Koşulları</h1><p class="date">Son güncelleme: %(date)s</p>
<p>Stans'ı kullanarak bu koşulları kabul etmiş olursun. Kabul etmiyorsan lütfen uygulamayı kullanma. Stans'ı %(owner)s işletir.</p>

<h2>Stans ne yapar</h2>
<p>Stans, bir aracın modifiyeyle nasıl görünebileceğini yapay zeka ile gösterir ve aracı sahnelere görsel ve kısa video olarak yerleştirir. Sonuçlar bir görünümün önizlemesidir. Parça uyumu konusunda tavsiye değildir; bir modifiyenin aracın için güvenli, yasal ya da mümkün olduğunu söylemez.</p>

<h2>Fotoğrafların ve sonuçların</h2>
<ul>
<li>Kullanma hakkın olan fotoğrafları kullan.</li>
<li>Fotoğraflarındaki hakların sende kalır. Bize yalnızca sonuçlarını üretmek ve saklamak için işleme izni verirsin.</li>
<li>Sonuçlarını kişisel ve ticari amaçla kullanabilirsin. Yapay zeka çıktısı başka görsellere benzeyebilir; nasıl kullandığından sen sorumlusun.</li>
</ul>

<h2>Kabul edilebilir kullanım</h2>
<p>Stans'ı yasa dışı, nefret içeren, cinsel ya da yanıltıcı içerik üretmek, aldatma amacıyla gerçek markaları ya da plakaları taklit etmek ya da hizmete müdahale etmek için kullanma. Bu kuralları çiğneyen bir isteği reddedebilir ya da hesabı kapatabiliriz.</p>
<ul>
<li>İnsan fotoğraflarını, o kişilerin görsellerini üretmek ya da değiştirmek için kullanma. Stans araçlar ve parçaları içindir.</li>
<li>Metin, fotoğraf ve sonuçlar otomatik olarak denetlenir. Kurallara aykırı olan engellenir ve ücret alınmaz.</li>
<li>İsteklerin tekrar tekrar engellenirse hesabında görsel üretimi durdurulur. Bir yanlışlık olduğunu düşünüyorsan bize yaz.</li>
<li>Her sonucun altındaki Bildir düğmesiyle o sonucu bildirebilirsin. Bildirimleri inceleriz; sonucu kaldırabilir ya da hesabı askıya alabiliriz.</li>
</ul>

<h2>Kredi, abonelik ve satın alma</h2>
<ul>
<li>Görsel ya da video üretmek kredi harcar. Tutar, onaylamadan önce gösterilir.</li>
<li>Stans Pro, her hafta kredi veren ve kendiliğinden yenilenen bir aboneliktir. Plan kredileri her hafta yenilenir ve sonraki haftaya devretmez.</li>
<li>Paketle alınan krediler hesabın durdukça silinmez.</li>
<li>Ödeme Apple Hesabından alınır. Abonelik, dönemin bitiminden en az 24 saat önce iptal edilmezse yenilenir. App Store hesap ayarlarından yönetebilir ya da iptal edebilirsin.</li>
<li>Bir üretim başarısız olursa kredisi iade edilir. Satın alma iadelerini Apple kendi kurallarına göre yürütür.</li>
<li>Kredilerin nakit karşılığı yoktur ve devredilemez.</li>
</ul>

<h2>Erişilebilirlik</h2>
<p>Stans'ı çalışır tutmaya çalışırız, ama her zaman erişilebilir olacağına ya da her sonucun beklediğin gibi çıkacağına söz vermeyiz.</p>

<h2>Sorumluluk</h2>
<p>Stans "olduğu gibi" sunulur. Yasanın izin verdiği ölçüde %(owner)s, dolaylı zararlardan ya da bir sonuca dayanarak verdiğin kararlardan (örneğin parça satın almak ya da taktırmak) sorumlu değildir.</p>

<h2>Değişiklikler ve hukuk</h2>
<p>Bu koşulları güncelleyebiliriz; yukarıdaki tarih son sürümü gösterir. Bu koşullara Türkiye Cumhuriyeti hukuku uygulanır; yaşadığın yerdeki tüketici haklarını sınırlamaz. Uygulamayı kullanımına Apple'ın standart lisans sözleşmesi de uygulanır.</p>

<h2>İletişim</h2>
<p>%(owner)s · %(mail)s</p>
""" % {"date": DATE["tr"], "owner": OWNER, "mail": mail})

page("tr", 3, "Destek", u"""
<h1>Destek</h1><p class="date">Genellikle iki iş günü içinde yanıtlarız.</p>
<div class="card"><p>%(mail)s adresine yaz. Ne yapmaya çalıştığını ve bir sonuç yanlış göründüyse hangi değişikliği ya da sahneyi seçtiğini yazarsan daha hızlı yardımcı oluruz.</p></div>

<h2>Sık sorulanlar</h2>
<h2 style="font-size:17px;margin-top:20px">Sonuç beklediğim gibi çıkmadı</h2>
<p>Aracın tamamını önden ya da arkadan çapraz açıyla gösteren, net ve iyi aydınlatılmış bir fotoğraf en iyi sonucu verir. Birkaç değişiklik birlikte iyi durmadıysa tek tek dene.</p>
<h2 style="font-size:17px;margin-top:20px">Üretim başarısız oldu. Kredim gitti mi?</h2>
<p>Hayır. Başarısız olan ya da iptal edilen üretimin kredisi kendiliğinden iade edilir.</p>
<h2 style="font-size:17px;margin-top:20px">Stans Pro'yu nasıl iptal ederim?</h2>
<p>iPhone'unda: Ayarlar → adın → Abonelikler → Stans. İadeleri Apple yürütür: <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.</p>
<h2 style="font-size:17px;margin-top:20px">Satın aldım ama görünmüyor</h2>
<p>Uygulamada Stans Pro'yu aç ve Geri Yükle'ye dokun. Düzelmezse bize yaz.</p>
<h2 style="font-size:17px;margin-top:20px">Verilerimi nasıl silerim?</h2>
<p>Tek bir çalışmayı garajından, her şeyi Ayarlar → Hesabı sil ile silebilirsin.</p>
""" % {"mail": mail})
print("written")
